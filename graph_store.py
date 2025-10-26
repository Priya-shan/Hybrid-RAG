from gremlin_python.driver import client
from config import Config
from typing import List, Dict
import re

class NeptuneGraphStore:
    def __init__(self):
        self.client = client.Client(
            f'wss://{Config.NEPTUNE_ENDPOINT}:{Config.NEPTUNE_PORT}/gremlin',
            'g',
            ssl=False
        )
    
    def build_graph(self, documents: List[Dict]):
        """Build knowledge graph"""
        print("\nBuilding Neptune graph...")
        
        for doc in documents:
            # Escape quotes in title
            clean_title = doc['metadata']['title'].replace('"', '\\"')
            self.client.submit(
                f"g.addV('Document').property('id', '{doc['id']}').property('title', \"{clean_title}\")"
            )
            
            # Extract entities
            entities = self._extract_entities(doc['text'])
            
            # Add entity nodes and relationships
            for entity_type, names in entities.items():
                for name in names:
                    # Upsert entity node: Add it only if it doesn't exist
                    self.client.submit(
                        f"g.V().has('{entity_type}', 'name', '{name}').fold()"
                        f".coalesce(unfold(), addV('{entity_type}').property('name', '{name}').property('id', '_{name}'))" # Add _ prefix to avoid ID clashes
                    )
                    
                    # Connect to document
                    self.client.submit(
                        f"""g.V().has('Document', 'id', '{doc['id']}').as('doc')
                           .V().has('{entity_type}', 'id', '_{name}').as('entity')
                           .addE('MENTIONS').from('doc').to('entity')"""
                    )
        
        print("✅ Graph built!")
    
    def _extract_entities(self, text: str) -> Dict:
        """Simple entity extraction"""
        entities = {'Drug': set(), 'Disease': set(), 'Gene': set()}
        
        text_lower = text.lower()
        
        # Drugs - USE LOWERCASE
        drugs = ['metformin', 'lisinopril', 'atorvastatin']
        for drug in drugs:
            if drug in text_lower:
                entities['Drug'].add(drug)
        
        # Diseases - USE LOWERCASE
        diseases = ['diabetes', 'hypertension', 'cardiovascular disease']
        for disease in diseases:
            if disease in text_lower:
                entities['Disease'].add(disease)
        
        # Genes - FIX: USE LOWERCASE
        if 'apoe' in text_lower:
            entities['Gene'].add('apoe') # <-- Corrected to lowercase
        
        return entities
    
    def find_relationships(self, entities: List[str]) -> List[Dict]:
        """Find paths between entities"""
        if len(entities) < 2:
            return []
        
        results = []
        for i in range(len(entities)):
            for j in range(i+1, len(entities)):
                entity_a = entities[i].lower()
                entity_b = entities[j].lower()
                
                # --- FIX: This is now a 2-HOP query to find a shared entity ---
                # Path: (a) -> doc1 -> (shared_entity) -> doc2 -> (b)
                query = f"""
                g.V().has('name', '{entity_a}').as('a')
                    .in('MENTIONS').out('MENTIONS')
                    .where(is(neq('a')))
                    .as('shared')
                    .in('MENTIONS').out('MENTIONS')
                    .has('name', '{entity_b}').as('b')
                    .select('a', 'shared', 'b')
                    .by('name')
                    .limit(5)
                """
                try:
                    print(f"--- DEBUG: Gremlin Query (2-hop) ---\n{query.strip()}\n----------------------------")
                    
                    paths = self.client.submit(query).all().result()

                    for path_map in paths:
                        # This will create a string like:
                        # "(metformin) -> (apoe) -> (atorvastatin)"
                        path_str = f"({path_map['a']}) -> ({path_map['shared']}) -> ({path_map['b']})"
                        results.append({'path': path_str})

                    # If no path was found, try the query in reverse
                    if not paths:
                        query_reverse = f"""
                        g.V().has('name', '{entity_b}').as('a')
                            .in('MENTIONS').out('MENTIONS')
                            .where(is(neq('a')))
                            .as('shared')
                            .in('MENTIONS').out('MENTIONS')
                            .has('name', '{entity_a}').as('b')
                            .select('a', 'shared', 'b')
                            .by('name')
                            .limit(5)
                        """
                        print(f"--- DEBUG: Gremlin Query (2-hop reverse) ---\n{query_reverse.strip()}\n----------------------------")
                        paths_reverse = self.client.submit(query_reverse).all().result()
                        for path_map in paths_reverse:
                            path_str = f"({path_map['b']}) -> ({path_map['shared']}) -> ({path_map['a']})"
                            results.append({'path': path_str})

                except Exception as e:
                    print(f"--- ERROR: Gremlin query failed ---")
                    print(e)
                    print("-----------------------------------")
                    pass
        
        return results