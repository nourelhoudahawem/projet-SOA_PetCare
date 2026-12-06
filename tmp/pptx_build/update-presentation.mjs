import fs from 'node:fs/promises';
import { pathToFileURL } from 'node:url';
import { PresentationFile, FileBlob } from 'file:///C:/Program%20Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1130-87-0_26.1130.87.0_x64__3k8sg7r9htsxt/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const root='C:/Users/ASUS TUF/Desktop/project';
const file=`${root}/output/PetCare_Presentation_Amelioree.pptx`;
const out=`${root}/tmp/pptx_build/PetCare_Presentation_Amelioree.updated.pptx`;
const helper='C:/Users/ASUS TUF/.codex/plugins/cache/openai-primary-runtime/presentations/26.1130.10127/skills/presentations/container_tools/artifact_tool_utils.mjs';
const {makeSpeakerNotesParagraphs}=await import(pathToFileURL(helper).href);
const p=await PresentationFile.importPptx(await FileBlob.load(file));
const scan=await p.inspect({select:'$.slides[*]',include:['index','elements.id','elements.text']});
function replace(i,oldText,newText){const a=scan.records[i].elements.find(e=>e.text===oldText);if(!a)throw new Error(`Missing text on slide ${i+1}: ${oldText}`);p.resolve(a.id).text=newText;}
function addText(slide,text,left,top,width,height,{size='8.5pt',color='#6E8E95',align='left'}={}){slide.shapes.add({geometry:'textbox',name:'Soutenance footer',position:{left,top,width,height},fill:'none',line:{style:'solid',fill:'none',width:0},text:{text,style:{fontSize:size,typeface:'Calibri',color,alignment:align,verticalAlignment:'middle',autoFit:'shrinkText',wrap:'square',insets:0}}});}
replace(0,'Projet LSI3  ·  Décembre 2026','PetCare  ·  Soutenance LSI3');
addText(p.slides.getItem(8),'PetCare  ·  Soutenance LSI3',48,502,420,18);
addText(p.slides.getItem(9),'PetCare  ·  Soutenance LSI3',48,509,420,18,{color:'#9FC3BF'});
const notes=[
[
'Intervenant 1 : présentez le besoin de la clinique : retrouver au même endroit les informations sur les animaux et leur suivi.',
'Intervenant 2 : annoncez le parcours : interface, échanges REST, service SOAP, catalogue XML et base MySQL. PetCare est une application universitaire de démonstration.',
'Transition : commençons par la difficulté à laquelle répond l’application.'
],
[
'Intervenant 1 : une clinique doit relier les coordonnées d’un propriétaire à ses animaux, puis à leurs rendez-vous et vaccinations.',
'Intervenant 2 : expliquez que des informations réparties entre plusieurs dossiers compliquent la recherche de l’historique. Les quatre cartes indiquent les données suivies par PetCare.',
'La question centrale est de garder ces dossiers liés et cohérents. Transition : voyons comment les services sont organisés pour cela.'
],
[
'Intervenant 1 : le navigateur affiche la page hébergée par Tomcat et envoie les demandes au serveur.',
'Intervenant 2 : le chemin REST traite les données métier et les enregistre dans MySQL. Le chemin SOAP calcule un rappel vaccinal. Le catalogue XML est lu séparément.',
'Les flèches représentent des appels distincts : REST n’appelle pas SOAP. Transition : regardons la partie visible par l’utilisateur.'
],
[
'Intervenant 1 : HTML décrit la structure de la page et CSS son apparence. JavaScript réagit aux clics et envoie les requêtes avec fetch.',
'Intervenant 2 : les formulaires et tableaux illustrent les espaces vétérinaire et propriétaire. Le sélecteur de rôle est une vue de démonstration, pas une authentification.',
'Le message vert représente une confirmation après une réponse réussie. Transition : suivons maintenant une requête REST.'
],
[
'Intervenant 1 : REST organise l’API en ressources identifiées par une URL. GET consulte, POST crée, PUT modifie et DELETE supprime.',
'Intervenant 2 : ici, POST /api/animals envoie un objet JSON. Jersey dirige la requête vers la ressource Java, qui renvoie un statut HTTP et une réponse JSON.',
'201 signifie que la création a réussi. Transition : les couches suivantes expliquent comment les données sont conservées.'
],
[
'Intervenant 1 : une clé primaire identifie une ligne. Une clé étrangère relie une ligne à une autre : chaque animal référence son propriétaire.',
'Intervenant 2 : rendez-vous et vaccinations référencent un animal. Les contraintes de clé étrangère empêchent de supprimer un enregistrement encore utilisé.',
'JPA décrit les entités, Hibernate traduit les opérations en SQL, le DAO gère la persistance et MySQL stocke les lignes. Transition : SOAP répond à un autre besoin métier.'
],
[
'Intervenant 1 : le client envoie à VaccinationService une date ISO et la durée de validité du vaccin en mois.',
'Intervenant 2 : VaccinationService délègue le calcul à ReminderService. Pour le 10 janvier 2026 et une validité de 12 mois, la date obtenue est le 10 janvier 2027.',
'SOAP transporte la requête et la réponse en XML. Si la date ou la durée n’est pas valide, le service renvoie un SOAP Fault. Transition : le catalogue utilise également XML, avec validation et recherche.'
],
[
'Intervenant 1 : le fichier XML contient les vaccins et leurs espèces. Le XSD définit les éléments autorisés et les limites de validité.',
'Intervenant 2 : JAXP lit et valide le document. XPath sélectionne les entrées correspondant à l’espèce choisie. CatalogService expose le résultat à l’interface.',
'La réponse de cette recherche est fournie par la ressource REST du catalogue ; ce n’est pas le service SOAP. Transition : voici les technologies qui rendent ces chemins possibles.'
],
[
'Intervenant 1 : Java 17 contient le code métier. Maven télécharge les bibliothèques et construit le fichier WAR, que Tomcat déploie.',
'Intervenant 2 : Jersey expose REST et JSON transporte les données. JPA et Hibernate relient les entités à MySQL via Connector/J. Metro fournit JAX-WS pour SOAP et JAXB associe les objets Java au XML.',
'Enfin, JAXP, XSD et XPath servent au catalogue. WSDL décrit le contrat SOAP. Transition : terminons par les trois scénarios de démonstration.'
],
[
'Intervenant 1 : le premier scénario crée un animal via REST et enregistre ses données dans MySQL.',
'Intervenant 2 : le deuxième envoie la date et la durée au service SOAP pour obtenir le rappel. Le troisième recherche un vaccin du catalogue XML par espèce.',
'Ces parcours illustrent des responsabilités complémentaires : REST gère les dossiers, SOAP calcule la date, et le catalogue XML fournit les vaccins. Concluez puis invitez aux questions.'
]
];
const sources=[
['README.md','Structure du projet et objectif.'],
['src/main/java/tn/petcare/model/Owner.java, Animal.java, Appointment.java, Vaccination.java'],
['src/main/webapp/WEB-INF/web.xml','Ressources REST, VaccinationService et CatalogService.'],
['src/main/webapp/index.html, app.css, app.js'],
['src/main/java/tn/petcare/rest/AnimalsResource.java'],
['src/main/java/tn/petcare/dao/CrudDao.java, service/CrudService.java et configuration JPA'],
['src/main/java/tn/petcare/soap/VaccinationService.java et service/ReminderService.java'],
['src/main/java/tn/petcare/xml/CatalogService.java et src/main/resources/xml/veterinary-catalog.xml, veterinary-catalog.xsd'],
['pom.xml et packages config, rest, dao, service, soap, xml'],
['Scénarios correspondant aux routes REST, à l’opération SOAP et au catalogue.']
];
for(let i=0;i<notes.length;i++){
 const s=p.slides.getItem(i);s.speakerNotes.text=makeSpeakerNotesParagraphs({cues:notes[i],sources:sources[i]});s.speakerNotes.setVisible(true);
}
await (await PresentationFile.exportPptx(p)).save(out);
console.log(JSON.stringify({slides:p.slides.items.length,out}));
