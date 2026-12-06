from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

ROOT = Path(r'C:\Users\ASUS TUF\Desktop\project')
CAP = Path(r'C:\Users\ASUS TUF\Desktop\petcare captures')
OUT = ROOT / 'output' / 'rapport'
ASSETS = ROOT / 'tmp' / 'report_review' / 'assets'
OUT.mkdir(parents=True, exist_ok=True)
ASSETS.mkdir(parents=True, exist_ok=True)

NAVY = '173B52'
TEAL = '168C89'
PALE = 'EAF4F4'
PALE2 = 'F2F6F8'
INK = '233746'
MUTED = '667987'
WHITE = 'FFFFFF'

source_images = {
    'structure': "Capture d'écran 2026-12-04 232238.png",
    'build': 'build sucess.png',
    'db_schema': '7642a0eb-376c-4032-96cd-746aa2e91591.jpg',
    'db_owners': 'd451433f-c9e6-46cf-bdf6-af90bd6448b4.jpg',
    'db_appointments': '9d95c3df-3090-4ade-879c-68f9b1bfe387.jpg',
    'db_vaccinations': 'ae25e32c-fc56-45af-ad89-cc4c8d9847ea.jpg',
    'db_animals': 'ae8092d7-471d-4139-9499-c756bb819b3c.jpg',
    'xml': 'catalogue.xml.png',
    'xsd': 'catalogue.xsd.png',
    'xpath_ui': 'valider xml.png',
    'xpath_api': 'xpath api.png',
    'rest_animals': 'api animals.png',
    'rest_owners': 'GET api owners.png',
    'rest_404': 'GET api animals 999.png',
    'rest_filter': "Capture d'écran 2026-12-05 011537.png",
    'rest_conflict': "Capture d'écran 2026-12-05 011749.png",
    'rest_update': "Capture d'écran 2026-12-05 011908.png",
    'soap_bad': "Capture d'écran 2026-12-04 004757.png",
    'soap_java': "Capture d'écran 2026-12-05 003538.png",
    'soap_web': "Capture d'écran 2026-12-05 005357.png",
    'owner_animals': "Capture d'écran 2026-12-05 005253.png",
    'owner_appointments': "Capture d'écran 2026-12-05 005604.png",
    'owner_vaccines': "Capture d'écran 2026-12-05 005658.png",
    'vet_owners': "Capture d'écran 2026-12-05 005827.png",
    'vet_animals': "Capture d'écran 2026-12-05 005946.png",
    'vet_appointments': "Capture d'écran 2026-12-05 010028.png",
    'vet_vaccines': "Capture d'écran 2026-12-05 010142.png",
    'tomcat': 'demarrage tomcat.png',
}

assets = {}
for key, name in source_images.items():
    src = CAP / name
    if not src.exists():
        continue
    image = Image.open(src).convert('RGB')
    if image.width > 1650:
        height = round(image.height * 1650 / image.width)
        image = image.resize((1650, height), Image.Resampling.LANCZOS)
    dest = ASSETS / f'{key}.jpg'
    image.save(dest, 'JPEG', quality=83, optimize=True)
    assets[key] = dest

def make_architecture_diagram(path: Path):
    w, h = 1650, 640
    im = Image.new('RGB', (w, h), 'white')
    d = ImageDraw.Draw(im)
    regular = ImageFont.truetype(r'C:\Windows\Fonts\arial.ttf', 26)
    bold = ImageFont.truetype(r'C:\Windows\Fonts\arialbd.ttf', 30)
    small = ImageFont.truetype(r'C:\Windows\Fonts\arial.ttf', 22)
    def box(x, y, bw, bh, title, detail, fill):
        d.rounded_rectangle((x, y, x+bw, y+bh), radius=18, fill=fill, outline='#B9D3D8', width=3)
        d.text((x+18, y+16), title, font=bold, fill=f'#{NAVY}')
        d.multiline_text((x+18, y+60), detail, font=small, fill=f'#{INK}', spacing=8)
    def arrow(x1, y, x2):
        d.line((x1, y, x2-18, y), fill=f'#{TEAL}', width=5)
        d.polygon([(x2-18,y-11),(x2,y),(x2-18,y+11)], fill=f'#{TEAL}')
    d.text((42, 22), 'PetCare - composants et échanges', font=bold, fill=f'#{NAVY}')
    y = 90
    xs = [40, 440, 840, 1240]
    bw, bh = 340, 150
    box(xs[0],y,bw,bh,'Navigateur','HTML / CSS / JavaScript\nfetch(), JSON', '#EAF4F4')
    box(xs[1],y,bw,bh,'Tomcat 10.1','WAR PetCare\nJersey REST + Metro SOAP', '#EEF2FA')
    box(xs[2],y,bw,bh,'Java métier','Resources REST\nServices + DAO / JPA', '#EAF4F4')
    box(xs[3],y,bw,bh,'MySQL 8','Schéma petcare\n4 tables relationnelles', '#FFF4E8')
    for i in range(3): arrow(xs[i]+bw+4, y+75, xs[i+1]-8)
    d.text((40, 285), 'REST : JSON sur /petcare/api  |  SOAP : XML sur /petcare/soap/vaccination', font=regular, fill=f'#{MUTED}')
    box(105,370,620,175,'Catalogue XML','CatalogService\nJAXP : XSD pour valider, XPath pour filtrer', '#F2F6F8')
    box(925,370,620,175,'Rappel vaccinal SOAP','VaccinationService -> ReminderService\nDate ISO + durée en mois -> nouvelle date', '#F2F6F8')
    d.line((760,445,890,445), fill=f'#{TEAL}', width=4)
    d.text((784,405), 'catalogue.xml\n+ XSD', font=small, fill=f'#{INK}', align='center')
    im.save(path, quality=94)

diagram = ASSETS / 'architecture.jpg'
make_architecture_diagram(diagram)

doc = Document()
section = doc.sections[0]
section.page_width = Inches(8.27)
section.page_height = Inches(11.69)
section.top_margin = Inches(.62)
section.bottom_margin = Inches(.62)
section.left_margin = Inches(.68)
section.right_margin = Inches(.68)
section.header_distance = Inches(.28)
section.footer_distance = Inches(.3)

styles = doc.styles
normal = styles['Normal']
normal.font.name = 'Arial'
normal.font.size = Pt(10.5)
normal.font.color.rgb = RGBColor.from_string(INK)
normal.paragraph_format.space_after = Pt(5)
normal.paragraph_format.line_spacing = 1.08
for name, size, color in [('Title', 28, NAVY), ('Heading 1', 19, NAVY), ('Heading 2', 13, TEAL), ('Heading 3', 11, NAVY)]:
    st = styles[name]
    st.font.name = 'Arial'
    st.font.size = Pt(size)
    st.font.bold = True
    st.font.color.rgb = RGBColor.from_string(color)
    st.paragraph_format.space_before = Pt(11 if name != 'Title' else 0)
    st.paragraph_format.space_after = Pt(6)
    st.paragraph_format.keep_with_next = True

def shade(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:fill'), fill)
    tc_pr.append(shd)

def set_cell_text(cell, text, bold=False, color=INK, size=9.2):
    cell.text = ''
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.space_before = Pt(2)
    for i, line in enumerate(str(text).split('\n')):
        if i:
            p.add_run().add_break()
        r = p.add_run(line)
        r.bold = bold
        r.font.name = 'Arial'
        r.font.size = Pt(size)
        r.font.color.rgb = RGBColor.from_string(color)
    cell.vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER

def table(headers, rows, widths=None, size=9.0):
    t = doc.add_table(rows=1, cols=len(headers))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.style = 'Table Grid'
    t.autofit = False
    for j, head in enumerate(headers):
        set_cell_text(t.rows[0].cells[j], head, bold=True, color=WHITE, size=size)
        shade(t.rows[0].cells[j], NAVY)
    tr_pr = t.rows[0]._tr.get_or_add_trPr()
    rep = OxmlElement('w:tblHeader')
    rep.set(qn('w:val'), 'true')
    tr_pr.append(rep)
    for idx, row in enumerate(rows):
        cells = t.add_row().cells
        for j, val in enumerate(row):
            set_cell_text(cells[j], val, size=size)
            if idx % 2 == 1:
                shade(cells[j], PALE2)
    if widths:
        for row in t.rows:
            for j, width in enumerate(widths):
                row.cells[j].width = Inches(width)
    doc.add_paragraph().paragraph_format.space_after = Pt(1)
    return t

def para(text='', style=None, bold_prefix=None, align=None, italic=False, size=None, color=None):
    p = doc.add_paragraph(style=style)
    if align is not None:
        p.alignment = align
    if bold_prefix and text.startswith(bold_prefix):
        a = p.add_run(bold_prefix)
        a.bold = True
        b = p.add_run(text[len(bold_prefix):])
        runs = [a,b]
    else:
        runs = [p.add_run(text)]
    for run in runs:
        run.italic = italic
        if size:
            run.font.size = Pt(size)
        if color:
            run.font.color.rgb = RGBColor.from_string(color)
    return p

def heading(text, level=1):
    return doc.add_heading(text, level=level)

def bullet(text):
    p = doc.add_paragraph(style='List Bullet')
    p.paragraph_format.left_indent = Inches(.24)
    p.paragraph_format.space_after = Pt(3)
    p.add_run(text)
    return p

def code(text):
    p = doc.add_paragraph()
    p.paragraph_format.left_indent = Inches(.18)
    p.paragraph_format.right_indent = Inches(.12)
    p.paragraph_format.space_before = Pt(3)
    p.paragraph_format.space_after = Pt(7)
    pPr = p._p.get_or_add_pPr()
    shd = OxmlElement('w:shd'); shd.set(qn('w:fill'), 'F1F5F7'); pPr.append(shd)
    r = p.add_run(text)
    r.font.name = 'Consolas'; r.font.size = Pt(9); r.font.color.rgb = RGBColor.from_string(NAVY)
    return p

def note(title, text, fill=PALE):
    t = doc.add_table(rows=1, cols=1)
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    c = t.cell(0,0); shade(c, fill); c.text = ''
    p = c.paragraphs[0]; p.paragraph_format.space_after = Pt(3)
    a=p.add_run(title+'  '); a.bold=True; a.font.color.rgb=RGBColor.from_string(NAVY); a.font.size=Pt(9.5)
    b=p.add_run(text); b.font.size=Pt(9.5); b.font.color.rgb=RGBColor.from_string(INK)
    doc.add_paragraph().paragraph_format.space_after=Pt(1)

def figure(key, caption, width=7.0, note_text=None):
    path = assets.get(key)
    if not path or not path.exists():
        return
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.keep_with_next = True
    p.add_run().add_picture(str(path), width=Inches(width))
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    cap.paragraph_format.space_after = Pt(7)
    cap.paragraph_format.keep_together = True
    r=cap.add_run(caption); r.italic=True; r.font.name='Arial'; r.font.size=Pt(8.5); r.font.color.rgb=RGBColor.from_string(MUTED)
    if note_text:
        para(note_text, size=8.7, color=MUTED, italic=True)

def page():
    doc.add_page_break()

def add_page_field(p):
    run = p.add_run()
    fld = OxmlElement('w:fldSimple')
    fld.set(qn('w:instr'), 'PAGE')
    run._r.addnext(fld)

# Header and footer
header = section.header.paragraphs[0]
header.alignment = WD_ALIGN_PARAGRAPH.RIGHT
r=header.add_run('PETCARE  -  RAPPORT DE MINI-PROJET SOA')
r.font.name='Arial'; r.font.size=Pt(8); r.font.color.rgb=RGBColor.from_string(MUTED)
footer = section.footer.paragraphs[0]
footer.alignment = WD_ALIGN_PARAGRAPH.LEFT
r=footer.add_run('LSI3  -  Année universitaire 2026-2027')
r.font.name='Arial'; r.font.size=Pt(8); r.font.color.rgb=RGBColor.from_string(MUTED)
footer.add_run('\t')
footer.paragraph_format.tab_stops.add_tab_stop(Inches(6.85))
add_page_field(footer)

# Cover
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(25)
r=p.add_run('UNIVERSITÉ DE SFAX'); r.bold=True; r.font.size=Pt(13); r.font.color.rgb=RGBColor.from_string(NAVY)
for text in ['FACULTÉ DES SCIENCES DE SFAX','Département d’Informatique et des Communications','Filière LSI3  -  Année universitaire 2026-2027']:
    p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after=Pt(3)
    rr=p.add_run(text); rr.font.name='Arial'; rr.font.size=Pt(10); rr.font.color.rgb=RGBColor.from_string(MUTED)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(25); p.paragraph_format.space_after=Pt(8)
r=p.add_run('MINI-PROJET - ARCHITECTURE SOA ET SERVICES WEB'); r.bold=True; r.font.size=Pt(12); r.font.color.rgb=RGBColor.from_string(TEAL)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(5); p.paragraph_format.space_after=Pt(4)
r=p.add_run('PetCare'); r.bold=True; r.font.size=Pt(34); r.font.color.rgb=RGBColor.from_string(NAVY)
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_after=Pt(15)
r=p.add_run('Conception et réalisation d’une application de gestion vétérinaire\norientée services : XML, XSD, XPath, SOAP, REST, JPA/MySQL et interface Web')
r.font.size=Pt(15); r.font.color.rgb=RGBColor.from_string(INK)
cover=doc.add_table(rows=1,cols=1); cover.alignment=WD_TABLE_ALIGNMENT.CENTER
c=cover.cell(0,0); shade(c,NAVY); c.text=''
p=c.paragraphs[0]; p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.paragraph_format.space_before=Pt(11); p.paragraph_format.space_after=Pt(11)
r=p.add_run('Une application Web, deux styles de services et un stockage relationnel partagé'); r.bold=True; r.font.size=Pt(12); r.font.color.rgb=RGBColor.from_string(WHITE)
para('Synthèse technique du projet', align=WD_ALIGN_PARAGRAPH.CENTER, size=11, color=TEAL)
para('PetCare est une application Maven en Java 17 packagée en WAR. Tomcat héberge l’interface Web, l’API REST Jersey et le service SOAP Metro. JPA/Hibernate relie les ressources REST à MySQL; le catalogue XML est validé par XSD et interrogé par XPath.', align=WD_ALIGN_PARAGRAPH.CENTER)
para('Réalisé par', align=WD_ALIGN_PARAGRAPH.CENTER, size=10, color=MUTED)
para('Nour Hawem', align=WD_ALIGN_PARAGRAPH.CENTER, size=14, color=NAVY)
para('Module : Architecture SOA et services Web', align=WD_ALIGN_PARAGRAPH.CENTER, size=10, color=MUTED)
para('Technologies : Java 17, Maven, Jakarta REST/Jersey, Jakarta XML-WS/Metro, JPA/Hibernate, MySQL, Tomcat 10.1, JAXP', align=WD_ALIGN_PARAGRAPH.CENTER, size=9.5, color=MUTED)

# Contents
page()
heading('Table des matières',1)
for line in [
    '1. Présentation du sujet et valeur ajoutée',
    '2. Architecture logicielle et découpage en couches',
    '3. Choix technologiques et justifications',
    '4. Modélisation et traitement XML avec XSD et XPath',
    '5. Description détaillée du service SOAP',
    '6. Description détaillée du service REST et de l’interface Web',
    '7. Captures des tests et validation de bout en bout',
    '8. Correspondance entre services Web et applications réparties',
    'Conclusion générale et limites actuelles',
]:
    p=doc.add_paragraph(); p.paragraph_format.space_after=Pt(7)
    rr=p.add_run(line); rr.font.size=Pt(11); rr.font.color.rgb=RGBColor.from_string(INK)
note('Lecture du rapport','Les chapitres 1 à 6 décrivent le système. Le chapitre 7 relie les essais et captures au code. Le chapitre 8 replace PetCare dans une architecture distribuée. Les noms d’écrans sont ceux des captures fournies.')

# 1
page(); heading('1. Présentation du sujet et valeur ajoutée',1)
heading('1.1 Problématique traitée',2)
para('Une clinique vétérinaire doit conserver des informations cohérentes sur les propriétaires, leurs animaux, les rendez-vous et les vaccinations. Une saisie incohérente peut associer un animal au mauvais propriétaire, créer un rendez-vous sans animal existant ou laisser supprimer une donnée encore référencée. PetCare rassemble ces opérations dans une application Web et protège les relations par des validations côté serveur et des contraintes relationnelles.')
para('Le projet sert également de démonstrateur d’architecture orientée services. Les mêmes données sont consultées par une interface Web et par des clients HTTP. La partie SOAP illustre un contrat XML formel pour un calcul métier, tandis que le catalogue vaccinal montre comment un document XML peut être contrôlé par XSD et filtré avec XPath.')
heading('1.2 Utilisateurs et consommateurs',2)
table(['Utilisateur ou système','Usage dans PetCare'],[
    ['Propriétaire (mode démo)','Consulte les animaux, demande un rendez-vous et visualise les vaccinations associées à un identifiant de propriétaire.'],
    ['Vétérinaire (mode démo)','Gère les propriétaires et les animaux, confirme ou refuse les rendez-vous, ajoute et modifie les vaccinations.'],
    ['Navigateur Web','Charge index.html depuis Tomcat; JavaScript appelle les ressources REST par fetch et appelle le SOAP pour calculer un rappel.'],
    ['Postman et SoapUI','Envoient des requêtes REST JSON et des enveloppes SOAP XML pour valider les échanges et les codes de réponse.'],
    ['Client Java généré','Utilise les classes proxy issues de wsimport pour appeler calculateNextReminder avec des méthodes Java typées.'],
],widths=[1.65,5.35])
heading('1.3 Objectifs et valeur ajoutée',2)
bullet('Centraliser les données vétérinaires autour de quatre entités reliées : Owner, Animal, Appointment et Vaccination.')
bullet('Exposer des opérations REST CRUD avec des statuts HTTP parlants et une représentation JSON.')
bullet('Exposer une opération SOAP et un WSDL, puis générer un proxy Java à partir de ce contrat.')
bullet('Séparer la validation structurelle du catalogue XML de ses consultations XPath.')
bullet('Présenter les échanges dans une interface accessible depuis un navigateur, sans client lourd.')
note('Limite fonctionnelle à retenir','Les espaces Propriétaire et Vétérinaire sont des vues de démonstration sélectionnables. Ils ne correspondent pas à des comptes authentifiés : le projet ne contient ni mécanisme de connexion ni gestion de rôles sécurisée.')

# 2
page(); heading('2. Architecture logicielle et découpage en couches',1)
para('Le dépôt est un projet Maven unique. Maven construit une archive WAR; Tomcat sert le site statique et héberge les deux services Web. REST et SOAP partagent le même contexte d’application et le même processus Tomcat, mais utilisent des formats et des points d’entrée distincts.')
p=doc.add_paragraph(); p.alignment=WD_ALIGN_PARAGRAPH.CENTER; p.add_run().add_picture(str(diagram),width=Inches(7.05))
p=doc.add_paragraph();p.alignment=WD_ALIGN_PARAGRAPH.CENTER;r=p.add_run('Figure 1. Vue logique des composants et des protocoles de PetCare.');r.italic=True;r.font.size=Pt(8.5);r.font.color.rgb=RGBColor.from_string(MUTED)
heading('2.1 Responsabilité des couches',2)
table(['Couche','Responsabilité','Éléments du projet'],[
    ['Interface','Affiche les vues et collecte les formulaires.','index.html, CSS, JavaScript et fetch().'],
    ['Exposition REST','Mappe URI et verbes HTTP sur des ressources Java; sérialise le JSON.','ApiConfig, OwnersResource, AnimalsResource, AppointmentsResource, VaccinationsResource, CatalogResource.'],
    ['Exposition SOAP','Reçoit l’enveloppe XML et publie le contrat WSDL.','Servlet Metro; VaccinationService sur /soap/vaccination.'],
    ['Services / DAO','Applique les règles et centralise les opérations JPA.','CrudService, CrudDao, ReminderService.'],
    ['Persistance','Mappe les objets Java sur les tables et gère les relations.','JPA, Hibernate, Jpa et persistence.xml.'],
    ['Données','Conserve propriétaires, animaux, rendez-vous et vaccinations.','MySQL, schéma petcare, quatre tables et clés étrangères.'],
    ['Catalogue','Charge les ressources XML du classpath, valide le XSD et exécute XPath.','CatalogService, veterinary-catalog.xml, veterinary-catalog.xsd.'],
],widths=[1.25,2.7,3.05],size=8.6)
heading('2.2 Cycle d’une requête REST',2)
code('Navigateur -> HTTP/JSON -> Jersey Resource -> CrudService / CrudDao -> JPA/Hibernate -> MySQL\nMySQL -> entité Java -> Jackson -> JSON -> Navigateur')
para('Le navigateur ne contacte pas MySQL directement. Jersey convertit la requête JSON en objet Java; la ressource vérifie les champs, puis délègue l’enregistrement au service et au DAO. Hibernate traduit les opérations JPA en SQL. La réponse suit le chemin inverse et revient au navigateur sous forme de JSON et d’un statut HTTP.')
heading('2.3 Cycle du service SOAP',2)
code('SoapUI ou proxy Java -> POST XML /petcare/soap/vaccination -> Metro -> VaccinationService -> ReminderService -> réponse XML')
para('Le calcul du rappel ne consulte pas la base de données. Il prend une date ISO et un nombre de mois, valide l’intervalle de 1 à 60, puis ajoute cette durée à la date avec java.time.LocalDate.')

# 3
page(); heading('3. Choix technologiques et justifications',1)
table(['Domaine','Technologie et version déclarée','Rôle dans le projet'],[
    ['Langage et build','Java 17, Maven','Compilation, gestion des dépendances et packaging final en WAR. Le plugin wsimport génère le proxy SOAP pendant le build.'],
    ['Serveur Web','Apache Tomcat 10.1','Conteneur Servlet Jakarta qui sert le site et héberge Jersey et Metro.'],
    ['API REST','Jakarta REST avec Jersey 3.1.11','Routage des ressources, méthodes HTTP et échange JSON.'],
    ['JSON et dates','Jackson, jackson-datatype-jsr310 2.18.3','Conversion entre JSON et objets Java; prise en charge des types LocalDate/LocalDateTime.'],
    ['SOAP','Metro / Jakarta XML-WS 4.0.5','Publication du service, génération du WSDL et traitement de SOAP Fault.'],
    ['Persistance','JPA et Hibernate ORM 6.6.59.Final','Mapping objet-relationnel, transactions et requêtes vers MySQL.'],
    ['SGBD','MySQL 8.4.13; Connector/J 9.5.0','Stockage relationnel et contrôle des clés étrangères et unicités.'],
    ['XML','JAXP : DOM, SchemaFactory, XPathFactory','Lecture du catalogue, validation XSD et extraction par XPath sans bibliothèque métier externe.'],
    ['Interface','HTML5, CSS3, JavaScript','Interface monopage servie sous le même contexte; appels REST avec fetch et appel SOAP pour le rappel.'],
],widths=[1.25,2.15,3.6],size=8.5)
heading('3.1 Pourquoi REST et SOAP coexistent',2)
para('REST convient aux opérations courantes de l’interface : ses URI décrivent des ressources et ses verbes GET, POST, PUT et DELETE rendent le CRUD simple à tester depuis un navigateur ou Postman. Les corps JSON sont compacts et les statuts HTTP expliquent le résultat.')
para('SOAP formalise une opération par WSDL et schéma XML. Un client Java peut générer un proxy typé et un logiciel tiers peut connaître le contrat avant d’envoyer une requête. Dans PetCare, SOAP est volontairement limité au calcul du prochain rappel vaccinal; REST porte le CRUD et l’accès au catalogue.')
note('Structure Maven','Le projet n’est pas un ensemble de plusieurs modules Maven. Il s’agit d’un seul projet WAR qui contient les packages config, dao, model, rest, service, soap et xml.')

# 4
page(); heading('4. Modélisation et traitement XML avec XSD et XPath',1)
para('Le fichier veterinary-catalog.xml contient le catalogue des vaccins et des actes de soin. Il est livré dans src/main/resources/xml afin d’être intégré dans l’application déployée. Le XSD déclare la structure attendue et les valeurs permises. CatalogService valide le document avant d’extraire les vaccins correspondants à une espèce.')
heading('4.1 Structure et contraintes du XSD',2)
table(['Élément','Contrainte effective','Conséquence'],[
    ['species','Énumération fermée : Chien, Chat ou Lapin.','Une autre valeur n’appartient pas au contrat du catalogue.'],
    ['validityMonths','xs:positiveInteger avec maxInclusive = 60.','La validité doit être comprise entre 1 et 60 mois.'],
    ['vaccine','Au moins un vaccin, chacun avec name, species, validityMonths; description facultative.','Un vaccin incomplet ou mal ordonné est rejeté à la validation.'],
    ['care','Élément facultatif répétable avec name, species et description.','Les actes de soin peuvent figurer dans le même document.'],
],widths=[1.35,2.75,2.9],size=8.8)
heading('4.2 Validation et interrogation XPath',2)
para('CatalogService crée un SchemaFactory à partir du XSD, attache le schéma au DocumentBuilder et analyse le XML en DOM. Le code désactive les DTD et l’accès externe aux DTD et schémas. XPathFactory évalue ensuite une expression de la forme suivante :')
code("/catalog/vaccine[species='Chat']")
para('La ressource REST GET /api/catalog/vaccines?species=Chat expose ce résultat; GET /api/catalog/validate déclenche une validation du catalogue. Les espèces sont sensibles à la graphie indiquée dans le XSD : Chat, Chien et Lapin.')
figure('xml','Figure 2. Catalogue XML livré avec l’application.',width=6.95)
figure('xsd','Figure 3. Schéma XSD : espèces autorisées et borne de validité vaccinale.',width=6.95)

# 5
page(); heading('5. Description détaillée du service SOAP',1)
heading('5.1 Contrat et opération',2)
para('Le point d’accès SOAP est publié par Metro à /petcare/soap/vaccination. Le WSDL décrit une seule opération : calculateNextReminder. Le client fournit vaccinationDate au format ISO AAAA-MM-JJ et validityMonths en nombre entier; la réponse contient nextReminderDate.')
table(['Élément','Valeur'],[
    ['WSDL','http://localhost:8090/petcare/soap/vaccination?wsdl'],
    ['Endpoint','http://localhost:8090/petcare/soap/vaccination'],
    ['Namespace','http://soap.petcare.tn/'],
    ['Opération','calculateNextReminder(vaccinationDate, validityMonths)'],
    ['Règles métier','Date ISO; durée comprise entre 1 et 60 mois; une entrée invalide déclenche un SOAP Fault.'],
],widths=[1.4,5.6])
heading('5.2 Déroulement de l’appel',2)
code('<pet:calculateNextReminder>\n  <pet:vaccinationDate>2026-01-10</pet:vaccinationDate>\n  <pet:validityMonths>12</pet:validityMonths>\n</pet:calculateNextReminder>\n\nRéponse : nextReminderDate = 2027-01-10')
para('VaccinationService délègue le calcul à ReminderService, qui utilise LocalDate.parse(...).plusMonths(...). Une date invalide ou une durée hors limites est transformée en SOAPFaultException. Les classes clientes générées par jaxws-maven-plugin se trouvent sous target/generated-sources/wsimport, dans le package tn.petcare.soap.contract.')
heading('5.3 SoapUI et proxy Java',2)
para('SoapUI peut charger le contrat WSDL et produire une requête XML conforme. Pendant le contrôle du projet, une requête initiale a renvoyé une faute de répartition car son namespace SOAP ne correspondait pas au contrat. La requête a ensuite été réalignée sur http://soap.petcare.tn/ et la durée mise à 12; le résultat retourné est 2027-01-10. La valeur 999 sert au test négatif et doit produire une faute de validation si l’enveloppe utilise le bon contrat.')
figure('soap_bad','Figure 4. Exécution SoapUI initiale : le Fault de dispatch signalait une enveloppe non conforme au namespace du WSDL. La requête valide utilise ensuite le namespace du contrat et validityMonths = 12.',width=6.9)
figure('soap_java','Figure 5. Le client Java généré appelle le proxy SOAP et affiche le rappel attendu : 2027-01-10.',width=6.9)

# 6
page(); heading('6. Description détaillée du service REST et de l’interface Web',1)
para('L’API REST est servie sous /petcare/api par Jersey. Les classes de ressources transforment une URI et une méthode HTTP en opération Java. Jackson sérialise les entités en JSON. Les ressources AnimalsResource, AppointmentsResource et VaccinationsResource acceptent le filtre ownerId pour retourner les données rattachées à un propriétaire.')
table(['Ressource','Opérations principales','Règle illustrée'],[
    ['/owners','GET, GET/{id}, POST, PUT/{id}, DELETE/{id}','E-mail valide et unique; suppression protégée si des animaux existent.'],
    ['/animals','GET, filtre ownerId, GET/{id}, POST, PUT/{id}, DELETE/{id}','Nom, espèce, âge positif ou nul et owner.id requis.'],
    ['/appointments','GET, filtre ownerId, GET/{id}, POST, PUT/{id}, DELETE/{id}','Un rendez-vous créé commence PENDING; statut modifiable par le vétérinaire.'],
    ['/vaccinations','GET, filtre ownerId, GET/{id}, POST, PUT/{id}, DELETE/{id}','Une vaccination est liée à un animal et possède une date.'],
    ['/catalog','GET /validate; GET /vaccines?species=...','Validation XSD et recherche XPath sur le catalogue XML.'],
],widths=[1.45,2.6,2.95],size=8.5)
heading('6.1 Codes de réponse REST',2)
table(['Statut','Sens dans PetCare'],[
    ['200 OK','Lecture ou mise à jour réussie.'],
    ['201 Created','Création réussie d’une ressource JSON. Cette version ne renseigne pas l’en-tête Location.'],
    ['204 No Content','Suppression réussie; le corps de réponse est vide par définition.'],
    ['400 Bad Request','Champs invalides, âge négatif, format ou association incorrecte.'],
    ['404 Not Found','Identifiant de ressource inexistant.'],
    ['409 Conflict','Contrainte unique ou relation existante empêchant l’opération.'],
],widths=[1.35,5.65],size=9)
heading('6.2 Interface Web',2)
para('La page index.html constitue l’interface principale. Le JavaScript lit les formulaires, construit les objets JSON, envoie les appels fetch vers l’API et rafraîchit les tableaux. Le sélecteur de rôle bascule entre les vues propriétaire et vétérinaire; il s’agit d’un scénario de démonstration, sans authentification côté serveur.')
para('Le navigateur, Tomcat et l’API partagent le même contexte de déploiement, ce qui évite de configurer un serveur frontal distinct pour les captures du projet. Le calcul du rappel SOAP et le catalogue XML sont également accessibles depuis cette page.')

# 7 evidence
page(); heading('7. Captures des tests et validation de bout en bout',1)
para('Les captures ci-dessous montrent les outils réellement utilisés : MySQL/phpMyAdmin pour les données, IntelliJ/Maven pour le build, Postman pour l’API REST, SoapUI ou le client Java pour SOAP et le navigateur pour l’interface. Les captures ont été prises pendant plusieurs séances de démonstration; le nombre d’enregistrements affichés varie donc selon le moment du test.')
note('Portée des tests','La capture Maven indique BUILD SUCCESS et précise qu’aucun test Maven automatisé n’est configuré. Les résultats REST et SOAP présentés sont des essais manuels visibles dans les outils. Le rapport ne déduit pas de taux de réussite global sans capture du Collection Runner.')
heading('7.1 Base MySQL et relations entre entités',2)
para('Le script database/petcare.sql crée le schéma petcare, les tables owner, animal, appointment et vaccination, puis insère les lignes initiales. Les clés étrangères relient animal à owner, puis rendez-vous et vaccination à animal. L’e-mail du propriétaire est unique; les suppressions d’entités référencées sont refusées.')
figure('db_schema','Figure 6. Schéma petcare dans phpMyAdmin : les quatre tables relationnelles utilisées par le projet.',width=7.0)
figure('db_owners','Figure 7. Données de la table owner : les deux propriétaires du jeu initial.',width=7.0)

page(); heading('7.1 Base MySQL et relations entre entités - suite',2)
figure('db_animals','Figure 8. Table animal : clés owner_id et enregistrements de démonstration ajoutés pendant les essais.',width=7.0)
figure('db_appointments','Figure 9. Table appointment : animal associé, date, motif et statut.',width=7.0)
figure('db_vaccinations','Figure 10. Table vaccination : vaccin et date liés à un animal.',width=7.0)
note('Lecture des captures','Le SQL d’initialisation contient deux propriétaires, deux animaux, un rendez-vous et une vaccination. Les captures phpMyAdmin affichent davantage d’animaux parce que des formulaires de test ont créé des lignes ensuite; ces lignes ne sont pas le jeu initial du script.')

page(); heading('7.2 XML, XSD et XPath',2)
para('Le catalogue est livré comme ressource XML et contrôlé à l’aide de son schéma XSD. Les captures IntelliJ rendent visibles les trois espèces admises et la borne supérieure de 60 mois. Le navigateur montre l’accès aux boutons de validation et de recherche; l’API expose les mêmes fonctions sous /api/catalog.')
figure('xml','Figure 11. Fichier veterinary-catalog.xml ouvert dans IntelliJ.',width=7.0)
figure('xsd','Figure 12. Fichier veterinary-catalog.xsd et restrictions de type.',width=7.0)

page(); heading('7.2 XML, XSD et XPath - résultats côté application',2)
figure('xpath_ui','Figure 13. Interface du catalogue : sélection d’espèce et résultat de recherche pour Chat.',width=7.0)
figure('xpath_api','Figure 14. Requête Postman préparée pour le filtre XPath REST species=Chat.',width=7.0)
para("La requête XPath utilisée par le service est /catalog/vaccine[species='Chat']. Le résultat présent dans le catalogue est le vaccin trivalent félin, d’une validité de 12 mois. L’interface déclenche aussi la validation du document contre veterinary-catalog.xsd.",size=9.5)

page(); heading('7.3 Tests du service REST avec Postman',2)
para('La base d’URL utilisée dans les captures est http://localhost:8090/petcare/api. Les requêtes GET n’ont pas de corps. Pour POST et PUT, le client doit envoyer Content-Type: application/json et placer l’objet JSON dans Body > raw > JSON.')
figure('rest_owners','Figure 15. GET /api/owners : réponse 200 OK contenant les propriétaires en JSON.',width=7.0)
figure('rest_animals','Figure 16. GET /api/animals : réponse 200 OK avec les animaux et leur propriétaire associé.',width=7.0)

page(); heading('7.3 Tests REST - erreurs et filtres',2)
figure('rest_404','Figure 17. GET /api/animals/999 : 404 Not Found et message Animal introuvable.',width=7.0)
figure('rest_filter','Figure 18. GET /api/animals?ownerId=1 : 200 OK et liste filtrée pour le propriétaire 1.',width=7.0)

page(); heading('7.3 Tests REST - intégrité et mise à jour',2)
figure('rest_conflict','Figure 19. POST /api/owners avec un e-mail déjà utilisé : 409 Conflict.',width=7.0)
figure('rest_update','Figure 20. PUT /api/animals/3 : mise à jour réussie avec réponse 200 OK.',width=7.0)
note('Correction de configuration Postman','Un objet JSON avait été placé dans Scripts > Pre-request. Postman l’exécutait comme du JavaScript et s’arrêtait sur SyntaxError avant d’envoyer l’appel. Un script Pre-request reste vide sauf besoin JavaScript; le JSON métier va sous Body > raw > JSON. Après correction, le GET de contrôle a reçu la réponse API attendue.')

page(); heading('7.4 Tests du service SOAP et du client proxy',2)
para('Le service SOAP partage le port HTTP de Tomcat mais utilise une URI et un format différents de REST. Un appel normal avec la date 2026-01-10 et une validité de 12 mois retourne 2027-01-10. La capture de l’interface et la sortie du client Java montrent le même résultat métier.')
figure('soap_web','Figure 21. Depuis l’interface Web, calcul du rappel : 2026-01-10 + 12 mois = 2027-01-10.',width=7.0)
figure('soap_java','Figure 22. Client Java généré : résultat du proxy SOAP et code de sortie nul.',width=7.0)

page(); heading('7.4 Tests SOAP - diagnostic SoapUI',2)
figure('soap_bad','Figure 23. Capture d’un essai SoapUI fautif : la réponse S:Fault mentionne une opération non reconnue. L’enveloppe a été corrigée ensuite pour employer le namespace http://soap.petcare.tn/; avec 12 mois, la date retournée est 2027-01-10.',width=7.0)
heading('7.5 Interface Web',2)
para('L’interface regroupe les vues propriétaire et vétérinaire. Les tableaux permettent d’observer les associations du modèle, les statuts du rendez-vous et les actions de modification. La présence d’enregistrements de démonstration est signalée; il ne s’agit pas d’un jeu de données de production.')

page(); heading('7.5 Interface Web - espace propriétaire',2)
figure('owner_animals','Figure 24. Vue propriétaire - liste des animaux rattachés à l’identifiant de démonstration.',width=7.0)
figure('owner_appointments','Figure 25. Vue propriétaire - demande et historique des rendez-vous.',width=7.0)

page(); heading('7.5 Interface Web - espace vétérinaire',2)
figure('vet_owners','Figure 26. Vue vétérinaire - gestion des propriétaires et de leurs coordonnées.',width=7.0)
figure('vet_animals','Figure 27. Vue vétérinaire - tableau des animaux et actions de modification.',width=7.0)

page(); heading('7.5 Interface Web - rendez-vous, vaccinations et SOAP',2)
figure('vet_appointments','Figure 28. Vue vétérinaire - rendez-vous avec actions Accepter et Refuser.',width=7.0)
figure('vet_vaccines','Figure 29. Vue vétérinaire - suivi des vaccinations par animal.',width=7.0)
figure('owner_vaccines','Figure 30. Vue propriétaire - historique vaccinal; capture d’un état sans enregistrement pour l’identifiant choisi.',width=7.0)

# 8
page(); heading('8. Correspondance entre services Web et applications réparties',1)
heading('8.1 Composants et échanges réseau',2)
para('Une application répartie fait coopérer plusieurs processus qui communiquent par un réseau. Dans le lancement local, le navigateur accède à Tomcat sur le port 8090; Tomcat utilise MySQL sur le port 3307 lorsque le script local est actif, ou sur un port configuré par l’environnement. Dans un déploiement standard, les ports sont configurables et la base peut utiliser son port usuel.')
para('REST et SOAP constituent deux contrats exposés par le même WAR. Le client Web envoie des requêtes REST JSON pour les données; le calcul de rappel passe par une enveloppe SOAP XML. Les deux traitements s’exécutent dans le serveur Java, mais les formats des messages et les mécanismes de contrat ne sont pas identiques.')
heading('8.2 Correspondance des concepts SOA',2)
table(['Concept','Implémentation SOAP','Implémentation REST'],[
    ['Service','VaccinationService sur /soap/vaccination; opération calculateNextReminder.','Ressources OwnersResource, AnimalsResource, AppointmentsResource, VaccinationsResource et CatalogResource.'],
    ['Contrat','WSDL et schéma XML; namespace http://soap.petcare.tn/.','URI, verbes HTTP, statuts et représentation JSON.'],
    ['Client','SoapUI ou classes Java générées par wsimport.','JavaScript fetch dans index.html ou Postman.'],
    ['Traitement serveur','Metro lit l’enveloppe XML, appelle la méthode Java et produit XML ou SOAP Fault.','Jersey route méthode et URI; Jackson convertit JSON; services/DAO exécutent la logique.'],
    ['Données','Le calcul de date ne persiste pas dans MySQL.','Les ressources CRUD lisent et modifient les entités JPA dans le schéma petcare.'],
],widths=[1.25,2.85,2.85],size=8.4)
heading('8.3 Positionnement face à RMI et CORBA',2)
table(['Critère','Java RMI','CORBA','Services Web PetCare'],[
    ['Interopérabilité','Naturel pour Java vers Java.','Multi-langage via IDL et ORB.','HTTP, JSON et XML ouverts, utilisables par des clients de plusieurs langages.'],
    ['Contrat','Interface Java Remote.','Fichier IDL et stubs.','WSDL/XSD pour SOAP; URI, verbes et JSON pour REST.'],
    ['Transport','JRMP, parfois difficile derrière des pare-feux.','IIOP et ORB à configurer.','HTTP sur le port du conteneur Web.'],
    ['Usage illustré','Pas utilisé dans PetCare.','Pas utilisé dans PetCare.','REST pour le CRUD et l’interface; SOAP pour le calcul formel de rappel.'],
],widths=[1.2,1.65,1.65,2.45],size=8.1)

page(); heading('Conclusion générale',1)
para('PetCare met en pratique une architecture SOA à taille pédagogique. Une interface Web consomme une API REST pour gérer les données vétérinaires; un service SOAP expose une opération de calcul avec un contrat WSDL; un catalogue XML est validé par XSD puis interrogé par XPath. JPA/Hibernate relie les entités Java à MySQL, et Maven produit le WAR déployé sur Tomcat.')
para('Les captures confirment le build Maven, les réponses REST 200, 404, 409 et 200 pour une mise à jour, la lecture du schéma et des lignes MySQL, l’interface Web, ainsi que le calcul du rappel 2027-01-10. Elles montrent aussi l’intérêt de vérifier à la fois le corps d’une requête et le contrat attendu : une enveloppe SOAP avec un namespace différent du WSDL échoue avant d’atteindre la règle métier.')
heading('Limites et pistes d’amélioration',2)
bullet('Ajouter une authentification et des rôles réels; les espaces actuels sont des modes de démonstration.')
bullet('Ajouter une suite de tests automatisés Maven et une capture du Collection Runner couvrant les scénarios REST complets.')
bullet('Nettoyer les lignes créées pendant les essais et uniformiser les valeurs d’espèce afin que les captures utilisent un jeu de démonstration stable.')
bullet('Ajouter des validations métier plus détaillées et documenter les réponses d’erreur dans le contrat de l’API.')
heading('Sources techniques du projet',2)
para('README.md; pom.xml; database/petcare.sql; src/main/java/tn/petcare; src/main/resources/xml/veterinary-catalog.xml; src/main/resources/xml/veterinary-catalog.xsd; src/main/resources/wsdl/VaccinationService.wsdl; src/main/webapp/index.html; collection Postman et requêtes SoapUI. Les versions mentionnées dans le rapport proviennent du pom.xml et de la configuration locale du projet.')

doc.core_properties.title = 'PetCare - Rapport de mini-projet SOA et services Web'
doc.core_properties.subject = 'REST, SOAP, JPA, MySQL et traitement XML'
doc.core_properties.author = 'Nour Hawem'
doc.core_properties.keywords = 'PetCare, SOA, REST, SOAP, JPA, XML'

outdoc = OUT / 'Rapport_PetCare_SOA_FR.docx'
doc.save(outdoc)
print(outdoc)
