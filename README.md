# NCBI Gene Search Web Application

A simple bioinformatics web application built using Flask and Biopython that allows users to search gene information directly from the NCBI Gene database.

---

## Project Overview

This project demonstrates how biological databases can be integrated into a web application using Python and Flask. Users can enter a gene name, and the application fetches relevant gene details from the NCBI Gene database using Biopython’s Entrez module.

The application displays:
- Gene Name
- Gene Description
- Organism Information

This project was developed as part of bioinformatics and web development practice to understand:
- Flask web framework
- HTML/CSS integration
- Form handling
- API/database communication
- Biopython Entrez usage
- Dynamic template rendering using Jinja2

---

## Technologies Used

- Python
- Flask
- Biopython
- HTML
- CSS
- Jinja2 Templates
- NCBI Entrez API

---

## Project Structure

```text
gene_search_app/
│
├── mainapp.py
│
├── static/
│   ├── style.css
│   └── result.css
│
└── templates/
    ├── index_2.html
    └── results.html