import fs from 'node:fs/promises';
import { PresentationFile, FileBlob } from 'file:///C:/Program%20Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1130-87-0_26.1130.87.0_x64__3k8sg7r9htsxt/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const input = 'C:/Users/ASUS TUF/Desktop/project/PetCare_source.pptx';
const out = 'C:/Users/ASUS TUF/Desktop/project/tmp/pptx_review';
const presentation = await PresentationFile.importPptx(await FileBlob.load(input));
const insp = await presentation.inspect({select:'$.slides[*]',include:['id','index','layout','title','elements.id','elements.kind','elements.text','elements.position','elements.style','elements.alt','notes.text']});
await fs.writeFile(`${out}/source.ndjson`, insp.ndjson, 'utf8');
const blob = await presentation.export({format:'webp',montage:true,scale:0.5});
await fs.writeFile(`${out}/montage.webp`, new Uint8Array(await blob.arrayBuffer()));
for(let i=0;i<presentation.slides.items.length;i++){
 const slide=presentation.slides.getItem(i);
 const png=await presentation.export({slide,format:'png',scale:1});
 await fs.writeFile(`${out}/slide-${String(i+1).padStart(2,'0')}.png`,new Uint8Array(await png.arrayBuffer()));
}
console.log(JSON.stringify({slides:presentation.slides.items.length,montage:`${out}/montage.webp`,inspect:`${out}/source.ndjson`}));
