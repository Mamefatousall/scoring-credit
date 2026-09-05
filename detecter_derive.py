from evidently.report import Report
from evidently.metric_preset import DataDriftPreset

from src.generer_donnees import generer_donnees

# reference_data : les données utilisées à l'entraînement (Chapitre 3 / TP1)
reference_data = generer_donnees().drop(columns=["decision"])

# current_data : simule les données de production récentes (avec une légère dérive)
current_data = generer_donnees().drop(columns=["decision"])
current_data["revenu"] = current_data["revenu"] * 1.15  # simulate un décalage de revenu

rapport = Report(metrics=[DataDriftPreset()])
rapport.run(reference_data=reference_data, current_data=current_data)
rapport.save_html("rapport_derive.html")

print("Rapport de dérive généré : rapport_derive.html")
