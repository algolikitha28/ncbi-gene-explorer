from flask import Flask, render_template, request
from Bio import Entrez

app = Flask(__name__)  # dundder stores the application process temporarily

# IMPORTANT (NCBI requirement)
Entrez.email = "dklikitha@gmail.com"

# Landing page
@app.route("/")
def home():
    return render_template("index_2.html")

# Result page after form submission
@app.route("/search", methods=["POST"])
def search():
    gene = request.form["name"]   # match input field name

    handle = Entrez.esearch(db="gene", term=gene, retmax=5)
    record = Entrez.read(handle)
    ids = record["IdList"]

    results = []

    for gene_id in ids:
        summary = Entrez.esummary(db="gene", id=gene_id)
        data = Entrez.read(summary)

        gene_info = data["DocumentSummarySet"]["DocumentSummary"][0]

        results.append({
            "name": gene_info["Name"],
            "description": gene_info["Description"],
            "organism": gene_info["Organism"]
        })

    return render_template("results.html", results=results, gene=gene)

if __name__ == "__main__":
    app.run(debug=True)