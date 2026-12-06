import { PresentationFile, FileBlob } from 'file:///C:/Program%20Files/WindowsApps/OpenAI.CodexPrimaryRuntime.v26-1130-87-0_26.1130.87.0_x64__3k8sg7r9htsxt/dependencies/node/node_modules/@oai/artifact-tool/dist/artifact_tool.mjs';
const p=await PresentationFile.importPptx(await FileBlob.load('C:/Users/ASUS TUF/Desktop/project/output/PetCare_Presentation_Amelioree.pptx'));
const r=await p.inspect({select:'$.slides[*]',include:['index','title']}); console.log(JSON.stringify({slideCount:p.slides.items.length, inspected:r.records.length}));
