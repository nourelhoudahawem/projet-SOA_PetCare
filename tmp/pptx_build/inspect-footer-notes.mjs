import { PresentationFile, FileBlob } from 'file:///C:/Program%20Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1130-87-0_26.1130.87.0_x64__3k8sg7r9htsxt/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const p=await PresentationFile.importPptx(await FileBlob.load('C:/Users/ASUS TUF/Desktop/project/output/PetCare_Presentation_Amelioree.pptx'));
const r=await p.inspect({select:'$.slides[*]',include:['index','title','elements.id','elements.text','elements.position','notes.text']});
for(const s of r.records){const e=(s.elements||[]).filter(x=>x.text?.includes('PetCare')||x.text?.includes('Soutenance'));console.log(JSON.stringify({i:s.index,title:s.title,footers:e.map(x=>({id:x.id,text:x.text,pos:x.position})),notes:s.notes?.text?.slice(0,350)}));}
