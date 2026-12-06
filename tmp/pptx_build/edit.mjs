import fs from 'node:fs/promises';
import path from 'node:path';
import { createHash } from 'node:crypto';
import { pathToFileURL } from 'node:url';
import { PresentationFile, FileBlob } from 'file:///C:/Program%20Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1130-87-0_26.1130.87.0_x64__3k8sg7r9htsxt/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';

const WORKSPACE = 'C:/Users/ASUS TUF/Desktop/project';
const INPUT = `${WORKSPACE}/PetCare_source.pptx`;
const STAGING = `${WORKSPACE}/tmp/pptx_build`;
const RENDER = `${WORKSPACE}/tmp/pptx_review/updated`;
const FINAL = `${WORKSPACE}/output/PetCare_Presentation_Amelioree.pptx`;
const SKILL = 'C:/Users/ASUS TUF/.codex/plugins/cache/openai-primary-runtime/presentations/26.1130.10127/skills/presentations';
const HELPER = `${SKILL}/container_tools/artifact_tool_utils.mjs`;
const RUNTIME_PYTHON = 'C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1130-87-0_26.1130.87.0_x64__3k8sg7r9htsxt/dependencies/python/python.exe';
process.env.RUNTIME_NODE_MODULES='C:/Program Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1130-87-0_26.1130.87.0_x64__3k8sg7r9htsxt/dependencies/node/node_modules';
const integrityValidatorPath = `${SKILL}/container_tools/inspect_presentation_package_integrity.py`;
const layoutValidatorPath = `${SKILL}/container_tools/inspect_presentation_layout_geometry.py`;

await fs.mkdir(STAGING,{recursive:true}); await fs.mkdir(RENDER,{recursive:true}); await fs.mkdir(path.dirname(FINAL),{recursive:true});
const presentation=await PresentationFile.importPptx(await FileBlob.load(INPUT));
const initial=await presentation.inspect({select:'$.slides[*]',include:['id','index','layout','title','elements.id','elements.kind','elements.text','elements.position','elements.style','elements.geometry','elements.alt','notes.text']});
const slides=initial.records;
if(slides.length!==14) throw new Error(`Expected 14 source slides, found ${slides.length}`);
function setText(slideIndex, oldText, nextText, occurrence=0){
  const rec=slides[slideIndex]; const found=rec.elements.filter(e=>e.text===oldText);
  if(found.length<=occurrence) throw new Error(`Expected occurrence ${occurrence+1} on source slide ${slideIndex+1} for ${JSON.stringify(oldText)}, got ${found.length}`);
  presentation.resolve(found[occurrence].id).text=nextText;
}
const {makeSpeakerNotesParagraphs,finalizePresentation}=await import(pathToFileURL(HELPER).href);
function notes(slideIndex,cues,sources){presentation.slides.getItem(slideIndex).speakerNotes.text=makeSpeakerNotesParagraphs({cues,sources});presentation.slides.getItem(slideIndex).speakerNotes.setVisible(true);}

// Slide 2: explain the context and problem while retaining the source's editable entity diagram.
setText(1,'01  /  PÉRIMÈTRE','01  /  CONTEXTE & PROBLÉMATIQUE');
setText(1,'Quatre dossiers structurent le suivi clinique','Des dossiers dispersés compliquent le suivi');
setText(1,'Propriétaires, animaux et actes de suivi sont consultés depuis une même application','La clinique doit relier propriétaires, animaux, rendez-vous et vaccinations.');
setText(1,'Identité et coordonnées','Créer et consulter les coordonnées');
setText(1,'Un propriétaire possède plusieurs animaux','Plusieurs animaux possibles');
setText(1,'Nom, espèce, âge','Enregistrer nom, espèce et âge');
setText(1,'Rattaché à un propriétaire','Relier au propriétaire');
setText(1,'Date, motif, statut','Demander ou consulter une visite');
setText(1,'Lié à un animal','Suivre le statut du rendez-vous');
setText(1,'Vaccin et date','Enregistrer vaccin et date');
setText(1,'Lié à un animal','Calculer le rappel avec SOAP',1);
presentation.delete(['sh/mtwrmxg7','sh/do3q9szq','sh/fadgzu58']);
setText(1,'Fil rouge : un formulaire crée une ressource, l’API la valide, puis la persistance l’enregistre.','Problématique : comment centraliser ces dossiers et suivre chaque animal de façon cohérente ?');
notes(1,[
  'Une clinique suit plusieurs dossiers reliés : le propriétaire, l’animal, les rendez-vous et les vaccinations.',
  'Quand ces informations sont dispersées, retrouver l’historique et organiser le suivi devient plus difficile.',
  'PetCare répond à ce besoin en reliant ces informations dans une application. Le catalogue des vaccins et le calcul des rappels complètent les quatre dossiers.'
],['src/main/java/tn/petcare/model/Owner.java, Animal.java, Appointment.java et Vaccination.java','README.md et code source du catalogue XML.']);

// Slide 3: keep REST, SOAP, and XML as distinct paths from the web client.
setText(2,'Un seul WAR, trois chemins de service','Une application, trois chemins indépendants');
setText(2,'Tomcat héberge la page web, l’API REST et l’endpoint SOAP ; la base et le catalogue XML restent séparés','Le navigateur appelle séparément REST, SOAP et le catalogue XML.');
notes(2,[
  'Tomcat héberge le WAR. Le navigateur accède à la page web et communique avec chaque service par une requête séparée.',
  'REST gère les ressources enregistrées dans MySQL. SOAP expose le calcul du rappel vaccinal. Le catalogue XML suit un troisième chemin.',
  'REST n’appelle pas SOAP. Les deux services sont indépendants et répondent à des besoins différents.'
],['src/main/webapp/WEB-INF/web.xml et src/main/java/tn/petcare/rest','tn.petcare.soap.VaccinationService, tn.petcare.service.ReminderService et tn.petcare.xml.CatalogService.']);

// Slide 5: replace the implementation-specific await note with the user-visible result.
setText(5,'05  /  API REST','04  /  API REST');
setText(6,'06  /  PERSISTANCE','05  /  PERSISTANCE');
setText(8,'08  /  SERVICE SOAP','06  /  SERVICE SOAP');
setText(9,'09  /  XML ET XPATH','07  /  XML ET XPATH');
setText(4,'Point clé : le formulaire est mémorisé avant await, puis réutilisé pour le reset et le rechargement.','Après la réponse du serveur, le navigateur actualise la liste des animaux.');
notes(4,[
  'Le navigateur transforme les champs du formulaire en objet JSON et envoie une requête POST.',
  'Jersey transmet la demande à la couche métier puis au DAO. Le DAO ouvre une transaction JPA et la base enregistre les données.',
  'Après le retour HTTP 201, l’interface recharge la liste avec une requête GET.'
],['src/main/webapp/js et src/main/java/tn/petcare/rest/AnimalsResource.java, service/CrudService.java, dao/CrudDao.java.']);

// Slide 9: show the ISO date format that the SOAP contract actually accepts.
setText(8,'10.01.2026\n+ 12 mois','2026-01-10\n+ 12 mois');
setText(8,'10.01.2027','2027-01-10');
notes(8,[
  'Le client envoie la date au format ISO et la durée de validité en mois.',
  'VaccinationService reçoit la requête SOAP, puis ReminderService calcule la date avec la durée donnée.',
  'Le serveur renvoie une réponse SOAP XML. Une date invalide ou une durée hors de la plage de 1 à 60 mois déclenche un SOAP Fault.'
],['src/main/java/tn/petcare/soap/VaccinationService.java et src/main/java/tn/petcare/service/ReminderService.java','src/main/resources/wsdl.']);

const C={navy:'#0B3039',navy2:'#123F49',ink:'#1B3A44',muted:'#5E7A82',teal:'#13A89E',mint:'#E6F4F1',orange:'#F2784B',yellow:'#FDBB47',blue:'#4C9FD6',green:'#2CA77A',white:'#FFFFFF',line:'#D9E6E3',light:'#F7FAF9'};
function addText(slide,text,left,top,width,height,{size='13pt',font='Calibri',color=C.ink,bold=false,align='left',valign='middle',name='Text',italic=false}={}){
 const s=slide.shapes.add({geometry:'textbox',name,position:{left,top,width,height},fill:'none',line:{style:'solid',fill:'none',width:0},text:{text,style:{fontSize:size,typeface:font,color,bold,italic,alignment:align,verticalAlignment:valign,autoFit:'shrinkText',wrap:'square',insets:0}}});
 return s;
}
function addBox(slide,left,top,width,height,fill,line=C.line,shadow='shadow-sm',name='Panel'){
 return slide.shapes.add({geometry:'roundRect',name,position:{left,top,width,height},fill,line:{style:'solid',fill:line,width:1},borderRadius:12,shadow});
}
function replaceSlideContents(index){const rec=slides[index];presentation.delete(rec.elements.map(e=>e.id));}

// Slide 12 in the source becomes a non-linear technology map. No arrows imply REST calls SOAP.
replaceSlideContents(11);
const tech=presentation.slides.getItem(11);
addText(tech,'08  /  TECHNOLOGIES','48',24,864,22,{size:'11pt',color:C.teal,bold:true,name:'Section kicker'});
addText(tech,'Une pile technique pour chaque responsabilité',48,48,864,44,{size:'28pt',font:'Cambria',color:C.ink,bold:true,name:'Title'});
addText(tech,'Chaque outil intervient à une étape précise, du navigateur au stockage',48,105.6,864,30,{size:'15pt',color:C.muted,name:'Subtitle'});
const technologies=[
 {n:'01',title:'Interface web',body:'HTML, CSS et JavaScript. Les formulaires déclenchent les appels fetch.',c:C.teal},
 {n:'02',title:'API REST',body:'Jersey relie les URL et verbes HTTP aux ressources Java. Les échanges utilisent JSON.',c:C.green},
 {n:'03',title:'Données',body:'JPA décrit les entités. Hibernate produit le SQL, Connector/J relie MySQL.',c:C.blue},
 {n:'04',title:'Service SOAP',body:'Metro JAX-WS expose le contrat. JAXB lie les données Java au XML.',c:C.orange},
 {n:'05',title:'Catalogue XML',body:'JAXP valide le document par XSD. XPath filtre les vaccins par espèce.',c:C.yellow},
 {n:'06',title:'Build et serveur',body:'Maven empaquette le WAR. Java 17 s’exécute sur Tomcat 10.1.',c:C.teal},
];
const cardW=274.66, cardH=132, gap=20, xs=[48,342.66,637.32], ys=[158,308];
for(let i=0;i<technologies.length;i++){
 const t=technologies[i],x=xs[i%3],y=ys[Math.floor(i/3)];
 addBox(tech,x,y,cardW,cardH,C.white,C.line,'shadow-sm',`technology-${t.n}`);
 tech.shapes.add({geometry:'roundRect',name:`technology-accent-${t.n}`,position:{left:x+16,top:y+18,width:34,height:34},fill:t.c,line:{style:'solid',fill:t.c,width:0},borderRadius:17});
 addText(tech,t.n,x+16,y+18,34,34,{size:'11pt',color:C.white,bold:true,align:'center',name:`technology-number-${t.n}`});
 addText(tech,t.title,x+60,y+17,cardW-78,38,{size:'16pt',font:'Calibri',color:C.ink,bold:true,name:`technology-title-${t.n}`});
 addText(tech,t.body,x+18,y+62,cardW-36,58,{size:'12.5pt',color:C.muted,valign:'top',name:`technology-role-${t.n}`});
}
addText(tech,'08',864,502,48,20,{size:'9pt',color:C.muted,align:'right',name:'Slide number'});
notes(11,[
 'Java 17 est le langage serveur. Maven gère les dépendances et assemble le fichier WAR que Tomcat héberge.',
 'Jersey expose l’API REST et JSON transporte les données. JPA décrit les entités, Hibernate traduit ces opérations en SQL et Connector/J communique avec MySQL.',
 'Metro JAX-WS expose SOAP, JAXB associe les objets Java aux éléments XML. Pour le catalogue, JAXP valide le XML par XSD et XPath sélectionne les éléments recherchés.'
],['pom.xml, src/main/java/tn/petcare/config, rest, dao, service, soap et xml.']);

// Slide 14 becomes a closing comparison with three independent service paths.
replaceSlideContents(13);
const close=presentation.slides.getItem(13); close.background.fill=C.navy;
addText(close,'09  /  DÉMONSTRATION','48',38.4,864,22,{size:'11pt',color:C.teal,bold:true,name:'Section kicker'});
addText(close,'Trois appels, trois responsabilités',48,67.2,864,48,{size:'30pt',font:'Cambria',color:C.white,bold:true,name:'Title'});
addText(close,'L’interface communique séparément avec REST, SOAP et le catalogue XML',48,129.6,864,30,{size:'15pt',color:'#BFE7E2',name:'Subtitle'});
const demos=[
 {n:'01',title:'REST',color:C.teal,body:['POST /api/animals','Jersey, service, DAO et JPA','MySQL · réponse JSON 201']},
 {n:'02',title:'SOAP',color:C.orange,body:['VaccinationService','ReminderService calcule la date','2026-01-10 + 12 mois = 2027-01-10']},
 {n:'03',title:'Catalogue XML',color:C.yellow,body:['species = Chat','XSD valide · XPath filtre','CatalogService renvoie les vaccins']},
];
const demoW=264,demoH=196,demoXs=[48,348,648],demoY=195;
for(let i=0;i<demos.length;i++){
 const d=demos[i],x=demoXs[i];
 addBox(close,x,demoY,demoW,demoH,C.navy2,'#315660','shadow-sm',`demo-${d.n}`);
 close.shapes.add({geometry:'roundRect',name:`demo-accent-${d.n}`,position:{left:x+18,top:demoY+18,width:38,height:38},fill:d.color,line:{style:'solid',fill:d.color,width:0},borderRadius:19});
 addText(close,d.n,x+18,demoY+18,38,38,{size:'12pt',color:C.navy,bold:true,align:'center',name:`demo-number-${d.n}`});
 addText(close,d.title,x+68,demoY+18,demoW-86,38,{size:'18pt',color:C.white,bold:true,name:`demo-title-${d.n}`});
 addText(close,d.body.join('\n'),x+18,demoY+74,demoW-36,104,{size:'13pt',color:'#D7E9E6',valign:'top',name:`demo-body-${d.n}`});
}
addText(close,'Les branches REST et SOAP sont autonomes. Le catalogue XML est consulté par son service REST.',48,411,864,24,{size:'12pt',color:'#BFE7E2',align:'center',name:'Independence note'});
addText(close,'Merci pour votre attention. Questions ?',48,455,864,42,{size:'22pt',font:'Cambria',color:C.teal,bold:true,align:'center',name:'Closing line'});
notes(13,[
 'Présentez trois appels distincts. REST crée et relit une ressource métier. SOAP calcule une date de rappel. La recherche du catalogue passe par CatalogService et renvoie la liste des vaccins.',
 'Le service SOAP ne dépend pas de REST. Le catalogue XML est lu par sa propre ressource REST.',
 'Concluez en résumant la séparation des responsabilités puis laissez la place aux questions.'
],['src/main/java/tn/petcare/rest/AnimalsResource.java, CatalogResource.java, soap/VaccinationService.java et service/ReminderService.java.']);

// Keep the project story and remove redundant validation and prototype-limit slides.
presentation.slides.keep([0,1,2,3,5,6,8,9,11,13]);
if(presentation.slides.items.length!==10) throw new Error(`Expected 10 final slides, found ${presentation.slides.items.length}`);
const after=await presentation.inspect({select:'$.slides[*]',include:['id','index','layout','title','elements.id','elements.kind','elements.text','elements.position','elements.style','notes.text']});
await fs.writeFile(`${STAGING}/final-content.ndjson`,after.ndjson,'utf8');
for(let i=0;i<presentation.slides.items.length;i++){
 const png=await presentation.export({slide:presentation.slides.getItem(i),format:'png',scale:1});
 await fs.writeFile(`${RENDER}/slide-${String(i+1).padStart(2,'0')}.png`,new Uint8Array(await png.arrayBuffer()));
}
const montage=await presentation.export({format:'webp',montage:true,scale:0.6});
await fs.writeFile(`${RENDER}/montage.webp`,new Uint8Array(await montage.arrayBuffer()));
const draft=`${STAGING}/candidate.pptx`;
await (await PresentationFile.exportPptx(presentation)).save(draft);
const sha=createHash('sha256').update(await fs.readFile(INPUT)).digest('hex');
const final=await finalizePresentation({
 workspaceDir:WORKSPACE,candidatePath:draft,finalPath:FINAL,pythonExecutable:RUNTIME_PYTHON,
 integrityValidatorPath,layoutValidatorPath,
 layoutArgs:['--expected-slide-size-emu','9144000,5143500','--validate-bullet-geometry','--cover-role','preserve'],
 requestedSlideCount:10,sourcePresentationPath:INPUT,
 requiredNativeTableOwnerSlides:[],requiredNativeChartOwnerSlides:[],
 fontPolicy:{basis:'reference',families:['Calibri','Cambria','Courier New'],referencePath:INPUT,referenceSha256:sha},
 verifyArtifactToolImport:true,receiptPath:`${STAGING}/PetCare_Presentation_Amelioree.validation.json`
});
console.log(JSON.stringify({slideCount:presentation.slides.items.length,draft,final,finalizer:final,render:RENDER}));



