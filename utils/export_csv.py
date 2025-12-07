import csv
import os

def exportar_auditoria_csv(registros, caminho="exports/auditoria.csv"):
    os.makedirs("exports", exist_ok=True)

    with open(caminho, mode="w", newline="", encoding="utf-8") as file:
        writer = csv.writer(file)
        writer.writerow(["ID", "Usuário", "Ação", "Detalhes", "Data"])

        for r in registros:
            writer.writerow([
                r["id"],
                r["usuario"] if r["usuario"] else "Sistema",
                r["acao"],
                r["detalhes"],
                r["criado_em"]
            ])

    return caminho