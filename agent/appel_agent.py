"""Appel de l'agent TenderPilot depuis Python, avec le SDK Microsoft Foundry.

L'agent garde dans le portail ses instructions, son moteur d'audit, ses données et son
programme d'audit : ce script lui envoie deux questions dans la même conversation,
puis affiche ses réponses.

Le point de terminaison du projet n'est jamais écrit dans le code : il est lu dans la
variable d'environnement FOUNDRY_PROJECT_ENDPOINT. Vous le trouvez sur la page Accueil
de votre projet Foundry.

Prérequis, depuis la racine du dépôt :
    pip install -r agent/requirements.txt
    az login

Puis, dans PowerShell :
    $env:FOUNDRY_PROJECT_ENDPOINT = "<point de terminaison de votre projet>"
    python agent/appel_agent.py

Ou, dans un terminal Linux ou macOS :
    export FOUNDRY_PROJECT_ENDPOINT="<point de terminaison de votre projet>"
    python agent/appel_agent.py
"""
import os
import sys

from azure.ai.projects import AIProjectClient
from azure.identity import DefaultAzureCredential

POINT_DE_TERMINAISON = os.environ.get("FOUNDRY_PROJECT_ENDPOINT")
NOM_AGENT = os.environ.get("TENDERPILOT_AGENT", "tenderpilot-ue")

if not POINT_DE_TERMINAISON:
    sys.exit("Définissez d'abord la variable FOUNDRY_PROJECT_ENDPOINT avec le point de terminaison de votre projet Foundry.")

projet = AIProjectClient(endpoint=POINT_DE_TERMINAISON, credential=DefaultAzureCredential())

# Client relié à l'agent : instructions, moteur, données et programme sont ceux du portail
client = projet.get_openai_client(agent_name=NOM_AGENT)
conversation = client.conversations.create()

print("Question 1 : rapport d'audit complet (environ 60 secondes)\n")
reponse = client.responses.create(
    conversation=conversation.id,
    input="Rédige le rapport d'audit complet pour le comité d'audit.",
)
print(reponse.output_text)

# Question de suivi dans la même conversation : l'agent garde le contexte
print("\n\nQuestion 2 : simulation\n")
suite = client.responses.create(
    conversation=conversation.id,
    input="Simule l'audit hors accords-cadres.",
)
print(suite.output_text)
