# SAMPLE_DOCS = [
#     {
#         'id': 'doc1',
#         'text': 'Metformin is the first-line treatment for type 2 diabetes. It reduces blood sugar levels.',
#         'metadata': {'title': 'Diabetes Treatment', 'year': 2024}
#     },
#     {
#         'id': 'doc2',
#         'text': 'Lisinopril treats hypertension. When combined with metformin, monitor kidney function.',
#         'metadata': {'title': 'Hypertension Management', 'year': 2024}
#     },
#     {
#         'id': 'doc3',
#         'text': 'APOE gene variants affect cardiovascular disease risk. Atorvastatin helps high-risk patients.',
#         'metadata': {'title': 'Genetic Risk Factors', 'year': 2024}
#     },
#     {
#         'id': 'doc4',
#         'text': 'Metformin and lisinopril together increase lactic acidosis risk in kidney disease patients.',
#         'metadata': {'title': 'Drug Interactions', 'year': 2024}
#     },
#     {
#         'id': 'doc5',
#         'text': 'Type 2 diabetes patients with APOE variants need adjusted metformin dosing.',
#         'metadata': {'title': 'Personalized Medicine', 'year': 2024}
#     }
# ]

# A larger, more complex dataset to test hybrid RAG
# The multi-hop question is:
# "What is the connection between Zylopram and renal failure?"
#
# The 2-hop path is:
# (zylopram) -> [doc18] -> (cyp2d6) -> [doc13] -> (renal failure)

SAMPLE_DOCS = [
    # --- Metformin / Lisinopril / APOE Cluster (docs 1-5) ---
    {
        'id': 'doc1',
        'text': 'Metformin is the first-line treatment for type 2 diabetes. It reduces blood sugar levels.',
        'metadata': {'title': 'Diabetes Treatment', 'year': 2024}
    },
    {
        'id': 'doc2',
        'text': 'Lisinopril treats hypertension. When combined with metformin, monitor kidney function.',
        'metadata': {'title': 'Hypertension Management', 'year': 2024}
    },
    {
        'id': 'doc3',
        'text': 'APOE gene variants affect cardiovascular disease risk. Atorvastatin helps high-risk patients.',
        'metadata': {'title': 'Genetic Risk Factors', 'year': 2024}
    },
    {
        'id': 'doc4',
        'text': 'Metformin and lisinopril together increase lactic acidosis risk in kidney disease patients.',
        'metadata': {'title': 'Drug Interactions', 'year': 2024}
    },
    {
        'id': 'doc5',
        'text': 'Type 2 diabetes patients with APOE variants need adjusted metformin dosing.',
        'metadata': {'title': 'Personalized Medicine', 'year': 2024}
    },
    
    # --- Zylopram Cluster (docs 6-10) ---
    # These docs are semantically distant from "renal failure"
    {
        'id': 'doc6',
        'text': 'Zylopram (Citalopram) is an SSRI used to treat major depressive disorder and anxiety.',
        'metadata': {'title': 'Zylopram Uses', 'year': 2023}
    },
    {
        'id': 'doc7',
        'text': 'Common side effects of Zylopram include nausea, dry mouth, and insomnia.',
        'metadata': {'title': 'SSRI Side Effects', 'year': 2023}
    },
    {
        'id': 'doc8',
        'text': 'Patient adherence to SSRI treatment is crucial for managing chronic depression.',
        'metadata': {'title': 'Mental Health Adherence', 'year': 2023}
    },
    {
        'id': 'doc9',
        'text': 'Zylopram should not be taken with MAO inhibitors due to risk of serotonin syndrome.',
        'metadata': {'title': 'Zylopram Contraindications', 'year': 2023}
    },
    {
        'id': 'doc10',
        'text': 'Warfarin, an anticoagulant, requires careful INR monitoring.',
        'metadata': {'title': 'Warfarin Guidelines', 'year': 2022}
    },
    
    # --- Renal Failure Cluster (docs 11-15) ---
    # These docs are semantically distant from "Zylopram"
    {
        'id': 'doc11',
        'text': 'Acute renal failure is a rapid loss of kidney function.',
        'metadata': {'title': 'Kidney Disease Basics', 'year': 2023}
    },
    {
        'id': 'doc12',
        'text': 'Patients on Warfarin with poor INR control are at higher risk of bleeding complications.',
        'metadata': {'title': 'Anticoagulation Risks', 'year': 2023}
    },
    {
        'id': 'doc13',
        'text': 'Individuals who are poor metabolizers via the CYP2D6 enzyme can have adverse drug reactions, including renal failure, from specific medications.',
        'metadata': {'title': 'Pharmacogenomics (CYP2D6)', 'year': 2024}
    },
    {
        'id': 'doc14',
        'text': 'Chronic kidney disease is a common comorbidity in hypertensive patients.',
        'metadata': {'title': 'Hypertension Comorbidities', 'year': 2022}
    },
    {
        'id': 'doc15',
        'text': 'Treatment for Warfarin overdose may include Vitamin K.',
        'metadata': {'title': 'Overdose Management', 'year': 2023}
    },

    # --- Connecting Documents (docs 16-20) ---
    # These docs bridge the clusters but are "noisy"
    {
        'id': 'doc16',
        'text': 'Genetic testing for CYP2D6 variants is becoming more common in personalized medicine.',
        'metadata': {'title': 'Genetic Testing', 'year': 2024}
    },
    {
        'id': 'doc17',
        'text': 'Renal failure can be caused by a variety of factors, including severe dehydration and drug toxicity.',
        'metadata': {'title': 'Causes of Kidney Failure', 'year': 2024}
    },
    {
        'id': 'doc18',
        'text': 'Zylopram (Citalopram) is primarily metabolized by the CYP2D6 and CYP2C19 enzymes in the liver.',
        'metadata': {'title': 'SSRI Metabolism', 'year': 2024}
    },
    {
        'id': 'doc19',
        'text': 'Some antidepressants can interfere with Warfarin metabolism, altering bleeding risk.',
        'metadata': {'title': 'SSRI-Warfarin Interaction', 'year': 2023}
    },
    {
        'id': 'doc20',
        'text': 'Patients with both depression and chronic kidney disease require complex treatment plans.',
        'metadata': {'title': 'Complex Comorbidities', 'year': 2023}
    },
]
