from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle, PageBreak


ROOT = Path(__file__).resolve().parents[1]
OUTPUT = ROOT / "output" / "pdf" / "PetCare-Rapport-technique.pdf"
OUTPUT.parent.mkdir(parents=True, exist_ok=True)

navy = colors.HexColor("#14324B")
teal = colors.HexColor("#137C83")
pale = colors.HexColor("#EAF4F5")
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="PetTitle", parent=styles["Title"], fontName="Helvetica-Bold", fontSize=25, leading=31, textColor=navy, alignment=TA_CENTER, spaceAfter=8))
styles.add(ParagraphStyle(name="PetSub", parent=styles["Normal"], fontSize=12, leading=18, textColor=teal, alignment=TA_CENTER, spaceAfter=20))
styles.add(ParagraphStyle(name="PetH1", parent=styles["Heading1"], fontSize=16, leading=20, textColor=navy, spaceBefore=8, spaceAfter=8))
styles.add(ParagraphStyle(name="PetH2", parent=styles["Heading2"], fontSize=11, leading=14, textColor=teal, spaceBefore=6, spaceAfter=4))
styles.add(ParagraphStyle(name="PetBody", parent=styles["BodyText"], fontSize=9.5, leading=14, spaceAfter=6))
styles.add(ParagraphStyle(name="PetSmall", parent=styles["BodyText"], fontSize=8, leading=11, textColor=colors.HexColor("#4B5963")))
styles.add(ParagraphStyle(name="PetCell", parent=styles["BodyText"], fontSize=8.2, leading=11))


def para(text, style="PetBody"):
    return Paragraph(text, styles[style])


def footer(canvas, doc):
    canvas.saveState()
    canvas.setStrokeColor(colors.HexColor("#D5E1E5"))
    canvas.line(18 * mm, 15 * mm, 192 * mm, 15 * mm)
    canvas.setFont("Helvetica", 8)
    canvas.setFillColor(colors.HexColor("#667781"))
    canvas.drawString(18 * mm, 10 * mm, "PetCare | Mini-projet LSI3 - Architecture SOA et Services Web")
    canvas.drawRightString(192 * mm, 10 * mm, f"Page {doc.page}")
    canvas.restoreState()


story = [
    Spacer(1, 16 * mm),
    para("PetCare", "PetTitle"),
    para("Gestion simplifiee d'une clinique veterinaire", "PetSub"),
    Spacer(1, 5 * mm),
    para("Rapport technique et guide de demonstration", "PetH1"),
    para("Mini-projet universitaire LSI3 | Annee 2026-2027 | 4 decembre 2026"),
    Spacer(1, 8 * mm),
    para("Objectif", "PetH2"),
    para("PetCare remplace les cahiers et fichiers disperses d'une petite clinique par une application web de gestion des proprietaires, animaux, rendez-vous et vaccinations. Le projet sert aussi de demonstration des architectures de services SOAP et REST, de la persistance JPA et des outils XML."),
    para("Perimetre", "PetH2"),
    para("Le proprietaire consulte ses animaux, demande un rendez-vous et consulte les vaccinations. Le veterinaire gere les proprietaires et animaux, traite les rendez-vous et ajoute des vaccinations. Les fonctions de paiement, notification et stock ne sont pas incluses."),
    para("Architecture", "PetH2"),
]

arch = [
    [para("Interface HTML / CSS / JavaScript", "PetCell")],
    [para("REST Jersey - JSON - proprietaires, animaux, rendez-vous, vaccinations", "PetCell")],
    [para("Services metier et DAO - JPA / Hibernate", "PetCell")],
    [para("MySQL", "PetCell")],
]
arch_table = Table(arch, colWidths=[166 * mm])
arch_table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, -1), pale), ("BOX", (0, 0), (-1, -1), 0.6, teal),
    ("INNERGRID", (0, 0), (-1, -1), 0.5, colors.white), ("ALIGN", (0, 0), (-1, -1), "CENTER"),
    ("TOPPADDING", (0, 0), (-1, -1), 7), ("BOTTOMPADDING", (0, 0), (-1, -1), 7),
]))
story.extend([arch_table, Spacer(1, 5 * mm), para("Un service SOAP Jakarta XML Web Services expose le calcul de rappel vaccinal et son WSDL. Le catalogue XML est valide par XSD et recherche par XPath/JAXP. Maven genere un proxy Java avec wsimport.", "PetBody"), PageBreak()])

story += [para("Technologies et responsabilites", "PetH1")]
tech_rows = [
    ["Technologie", "Responsabilite dans PetCare"],
    ["Java 17 / Maven", "Code serveur et construction du WAR deployable."],
    ["Jakarta REST / Jersey", "Ressources JSON CRUD avec verbes HTTP et codes de reponse."],
    ["JPA / Hibernate / MySQL", "Entites relationnelles, associations et acces persistant aux donnees."],
    ["Jakarta XML Web Services / JAXB", "Contrat et messages SOAP; WSDL consultable et types XML."],
    ["XML / XSD / XPath / JAXP", "Catalogue structure, contraintes de validation et recherche par espece."],
    ["HTML / CSS / JavaScript", "Interface responsive qui appelle les endpoints REST et SOAP."],
    ["Postman / SoapUI", "Outils de demonstration des contrats REST et SOAP."],
]
table = Table([[para(c, "PetCell") for c in row] for row in tech_rows], colWidths=[48 * mm, 118 * mm], repeatRows=1)
table.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), navy), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#C8D6DB")),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, pale]),
    ("VALIGN", (0, 0), (-1, -1), "TOP"), ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
]))
story += [table, para("Modele de donnees", "PetH2"), para("OWNER (id, name, phone, email) 1—N ANIMAL (id, name, species, age, owner_id). ANIMAL 1—N APPOINTMENT (id, animal_id, appointment_date, reason, status) et ANIMAL 1—N VACCINATION (id, animal_id, vaccine_name, vaccination_date). Les cles etrangeres protegent les relations; les suppressions de parents references renvoient un conflit."), para("Statuts de rendez-vous: PENDING, CONFIRMED, REJECTED et COMPLETED. Le schema est fourni dans database/petcare.sql avec des donnees de demonstration."), para("Structure du code", "PetH2"), para("tn.petcare.model contient les entites; dao/service la persistance et les regles; rest les ressources HTTP; soap le service et client SOAP; xml la validation XSD et les requetes XPath; config les configurations Jersey/JPA/JSON. L'interface se trouve dans src/main/webapp."), PageBreak()]

story += [para("Verification et lancement", "PetH1"), para("Verification effectuee", "PetH2")]
test_rows = [
    ["Controle", "Resultat"],
    ["Compilation Maven Java 17 et construction WAR", "Reussie: le package Maven compile les classes et genere target/petcare.war."],
    ["JavaScript, JSON, XML et differences", "Syntaxe JavaScript, format JSON/XML et git diff --check verifies."],
    ["Cycle SOAP", "Proxy genere depuis WSDL; appel local avec 2026-01-10 et 12 mois -> 2027-01-10; entree invalide -> SOAP Fault."],
    ["Deploiement complet MySQL + Tomcat", "Reussi sur MySQL 8.4.13 et Tomcat 10.1.62. Interface et WSDL HTTP 200; REST CRUD, statuts HTTP, SOAP, XSD et XPath passes."],
]
t2 = Table([[para(c, "PetCell") for c in row] for row in test_rows], colWidths=[54 * mm, 112 * mm], repeatRows=1)
t2.setStyle(TableStyle([
    ("BACKGROUND", (0, 0), (-1, 0), navy), ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
    ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#C8D6DB")),
    ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.white, pale]), ("VALIGN", (0, 0), (-1, -1), "TOP"),
    ("TOPPADDING", (0, 0), (-1, -1), 6), ("BOTTOMPADDING", (0, 0), (-1, -1), 6),
]))
story += [t2, para("Lancement Windows", "PetH2"), para("Avec Java 17 installe, placer les archives MySQL 8.4 et Tomcat 10.1 dans target/runtime-download (voir README), lancer scripts/install-local-runtime.ps1, executer mvn package, puis scripts/start-local.ps1. L'interface est sur http://localhost:8090/petcare/. Utiliser scripts/stop-local.ps1 a la fin."), para("Scenarios de presentation", "PetH2"), para("1. Executer la collection Postman dans l'ordre pour creer, lire, modifier et supprimer les donnees de test. 2. Ouvrir le WSDL et appeler le calcul SOAP; une date incorrecte doit donner un Fault. 3. Valider le catalogue XML et interroger les vaccins de Chat par XPath. 4. Montrer l'interface proprietaire puis veterinaire."), para("Limite fonctionnelle connue", "PetH2"), para("Le changement de role dans l'interface est un mode de demonstration. Il n'existe ni comptes ni authentification, car le sujet ne precise pas de mecanisme de connexion. Les filtres ownerId facilitent la demonstration mais ne constituent pas une isolation securisee entre utilisateurs."), para("Livrables", "PetH2"), para("Le depot contient le projet Maven, schema SQL, catalogue XML/XSD, contrat WSDL, exemple de requete SOAP, collection Postman, scripts locaux, README et plan de video. Les captures SoapUI doivent etre prises depuis une execution reelle pendant la demonstration; aucune capture fictive n'est incluse."), para("Document genere depuis l'etat du depot au 4 decembre 2026.", "PetSmall")]

doc = SimpleDocTemplate(str(OUTPUT), pagesize=A4, rightMargin=22 * mm, leftMargin=22 * mm, topMargin=18 * mm, bottomMargin=22 * mm, title="PetCare - Rapport technique", author="Equipe PetCare")
doc.build(story, onFirstPage=footer, onLaterPages=footer)
print(OUTPUT)
