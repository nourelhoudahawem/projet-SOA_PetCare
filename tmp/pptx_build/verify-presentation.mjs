import fs from 'node:fs/promises';
import {PresentationFile,FileBlob} from 'file:///C:/Program%20Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1130-87-0_26.1130.87.0_x64__3k8sg7r9htsxt/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const p=await PresentationFile.importPptx(await FileBlob.load('C:/Users/ASUS TUF/Desktop/project/output/PetCare_Presentation_Amelioree.pptx'));
for(const n of [0,1,8,9]){const b=await p.export({slide:p.slides.getItem(n),format:'png',scale:1});await fs.writeFile(`C:/Users/ASUS TUF/Desktop/project/tmp/pptx_review/verified-${n+1}.png`,new Uint8Array(await b.arrayBuffer()));}
const x=await p.inspect({select:'$.slides[*]',include:['index','title','notes.text']});console.log(JSON.stringify({slides:p.slides.items.length,notes:x.records.filter(s=>(s.notes?.text||'').includes('Intervenant')).length,notesLengths:x.records.map(s=>s.notes?.text?.length||0)}));
