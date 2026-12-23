const VERSION = '1789aaa94cd4f2a4';
const ASSETS = {
  "index.html": "e928f821f75d8f3f27b633342e092cdc7e78c8810f9668f6f1b3bf36d1d3b951",
  "archive.js": "816c1db336e2ebf2270013e2ec38de0593f44932fbe5ffc7c1d533331eaeeb60",
  "manifest.webmanifest": "b0ce75741f352ae42f24c965472acaaa1f6105d44773c7f7ebd1235e812901cf",
  "icon-192.png": "7bd8c3feb18343c2de76119cc103ae2ad7f37f6e0493db20db6631b0f52f675a",
  "icon-512.png": "27890e0dcf6b37a2f7ff37e79e15eaf9ba10301be1ace37468f912cfa4e86013",
  "media/abductor.gif": "5d8ccca85b03ce3197cee1ae3edd0cc3d1ab10d319f0b33c0c9e5617cecd4167",
  "media/adductor.gif": "e001a89ef7c566bb66a6266516acb61afb1957e8ff84265a388740539c762a4a",
  "media/affondi.gif": "609e4f1fd3065c6a7275e2e11390ead2b879c4761445e93557236e746836beb8",
  "media/crunch.gif": "50cca78d6c9bbd88cb5151ea44e33ea8f245405190d8bcc68ade576844b4f453",
  "media/curlincline.gif": "7042e76a6c984d1ae82842e937ab0afab891968b59e6671a6f613f23d93fc7a8",
  "media/curlleg.gif": "fcb40aa46c5d3f392c46031bd51ab049f6cc1998a56db7a0ce3cff27408652d5",
  "media/curlstand.gif": "4e8455fbd6e9fa0f1f9d6e6ef5b00fec2019938a21cd8b702b40cce4a50e4d3e",
  "media/deadbug.gif": "9b3b5a5fbdb38849c39318f33ef8bdc8cd254a93ab2d28e1089c55001145e909",
  "media/french.gif": "fb3f10573c19091b858a9a8b16c84f23a853d990f955f098dc45bd61227e0d0c",
  "media/hip.gif": "c36b6ced2dacb81cd764105afa295ac5de72b5853040b65564f6b402c643ed1e",
  "media/hyper.gif": "b3a1f5f1496fba76047d81d96e3d85708695b03386389880347d60e4879a0c50",
  "media/lat.gif": "276f751e4f4a2630f4ac6c0a06ecef3b2581d4b5b3b0b94b51a59de0dfe5602e",
  "media/laterali.gif": "293a0e078d776a5ae036f3318856eb6a7489ad1a915cc15e64771f876c921693",
  "media/plank.gif": "bd5aaa514e505367aea30cb39f14e3e1d8de9e355bdc68570982ff9de2a88362",
  "media/pressa.gif": "24874e3b226c6b9a7d02b0243e90023f60d2b663c39034bd2e2045e8a78fb502",
  "media/pulley.gif": "e4fc7dfb154194e1cc667be162405f310924ca1f8b93761f0e9004e6ec3af8b9",
  "media/pushdown.gif": "d903e1ab48a2aa140219c71c4c872987b71e21fe3a792f416da362464e8b311f",
  "media/rdl.gif": "fa634424502164c42129c3b8e0009eade26d4ae2c2fe1d5ff3a51ccf33cdea58",
  "media/row.gif": "7bc50811fde983c0c4dbecae775d05394567955c28ba39737b9c239ea4940911",
  "media/shoulder.gif": "375ebf00027c1b59957f78caa0ccf34d291c838d86bbaf0c87321c188f073c0a",
  "media/side.gif": "e9de947aaa254be35f87af1b04996223803357318bc9b3cc8d24519aa7267969",
  "media/slanci.gif": "9dc137cfcbcf2ccd5697c7657e0cad613647a91e21718416a3b88ae8135283d0",
  "media/y.gif": "00738ffe54bd5a524bfa1c41bbf8817394b5f033fa834dac1e94bd783683d69a",
  "media-map.js": "9a8327841af8d0fe1f6eeb3eecbbb2531d597cd061f234fa50fd2c93e13564a2",
  "media/abductor-loop.webp": "7a422f2e17d718e0421beab25c81baa6f358f6784bcd454f9c25e973fb217287",
  "media/abductor.webp": "61f300743f44a17a45826f7216af10af68d11864e789d9c17f0f2a8b55ee689b",
  "media/adductor-loop.webp": "70221b3c1560cd675c6e87956c02a61db75ab09fbbd78e0a1823dccfa855d6bf",
  "media/adductor.webp": "bb030b0e6d566cbbdace74eaa5bc1194ab11e73b709bd6bf81576f8df8f5a6b2",
  "media/affondi-loop.webp": "1e196b050892ccb9f06010e373877102f17d57ba57d3e8895d4868481978be7f",
  "media/affondi.webp": "120aad7909893f53ff785ccb34aca100337f65a557387623df3335916163e14c",
  "media/crunch-loop.webp": "2587dce4dfbf8cf2c2e56d9e0192ea722af5e529b5b24eb1830c4f5b4f116a60",
  "media/crunch.webp": "199098d1ec954e0714389db9cee9d8b88e09964348e1311d8eef63a5b0a88525",
  "media/curlincline-loop.webp": "5c9b9adc6e74ac2d2f84fc8bb52f3b5338b0f7df16293e90ced653c9c4866688",
  "media/curlincline.webp": "10be1eeda715fe4a7950ba7ae3150500a96807e59319c90981a7192cbf1634a4",
  "media/curlleg-loop.webp": "2df99a5fab3e7de7807cc1eb23ad13f2acf5b5e8fb6c4f7f8e4bbfe2e4ee264b",
  "media/curlleg.webp": "7162b68698704a5c789d5ad7ec556d6edba263c7610cd946b4e94e0c9b195fee",
  "media/curlstand-loop.webp": "7ff7377a0d64259eefc2743d1436b829c4cb195f8ab9bc1713c47471ed737bc9",
  "media/curlstand.webp": "9a7c756f825bb5520726ca53ae8aed139b8e3409a090769f0bb04c95ae7a8d53",
  "media/deadbug-loop.webp": "ea5267c081949ba58a31de2060db02ceb7cef3b41f1660f6072cec0faaf6f9e0",
  "media/deadbug.webp": "ced2c2fe23b87280f68b9d84f93ae28b4b9f9a22b7c6e7874d942bb38e61931b",
  "media/laterali-loop.webp": "3abf6e278bd74ae35394fbf11a0d0e38d7fb1a44ea3ddcaa4415bffd322abdcb",
  "media/laterali.webp": "fed7a7e3e1f7f7d0f8c0543e136945110c1da2611c5fbbf45be9663d7c920bc5",
  "media/plank.webp": "f67180e6780a01208a3b997d1688a8c8357ac05018d713d6282046666c4da0d4",
  "media/pressa-loop.webp": "f17b9c45ad618ec73f47c119650980910bb9800f190ce697acd0b2e2ed056c5f",
  "media/pressa.webp": "cad2da0e3e57407c33741a4cf106a5efba39e1ed456aa31b8619869c9d6e2e6f",
  "media/pushdown-loop.webp": "f2262a78d0dcb7de24ac4fd76541012e41ebf73665d7a8b438d6ff79afac6598",
  "media/pushdown.webp": "8131f68189016f2f6661e93c0534e19e80630c9751dd7ff671124b09e6ebc419",
  "media/rdl-loop.webp": "12fdc2880b3c2cfa5f69baea54302b609191fb065299eb8593bf1ebebb5f7522",
  "media/rdl.webp": "528006182a0f2fb7a3276ddfba5bd5760aaccc78517135ee45ef92ae19bee349",
  "media/row-loop.webp": "97f2a8c76cd938ccde4c6908e6c98cf64c4ca503494f6482f14171b4bb6a3f21",
  "media/row.webp": "58ab8adec15e825945381916e1a5c8ce0c83eff1318dd1ba74ce59821c9ab25a",
  "media/side.webp": "bbd617e0efc56d78dc8f26f43ca7acfa228e41272ddea21ef5c3b0f83bd6030a",
  "media/y-loop.webp": "e31f6e5aa5b205d2a19c96b3e3e535705bfd20fc832a4dde2674e25c3fda79b0",
  "media/y.webp": "7954831ea6c297eabd4693476ec2c9db17510c1b17e16fbdf662f4c2b912a030",
  "variants/abductor-donna-loop.webp": "d4fc2043fe4a723580b07810c9cc4665ade01ac937bf8932d4bce8ac75021e47",
  "variants/abductor-donna.webp": "1252f67f8299071aab244b4e00084249ee06e4461bb817db9a60fdb3952b95c1",
  "variants/abductor-uomo-loop.webp": "bca3d91743dda23823a473d34f23fa4b040587e392a3850a9fd6387134f5a628",
  "variants/abductor-uomo.webp": "e1bb10210828bcb5b511b60d45bae05aaa0b93d2b1280e9d7094730bcb29e84e",
  "variants/adductor-donna-loop.webp": "446a132c91a43d74506e67976bb321daa7bb74dba45344aad4a37b7eeb1f43e1",
  "variants/adductor-donna.webp": "992c698e3a52cf026a8563d580c64b79db1124598b01c3e326b67debe0de7c0c",
  "variants/adductor-uomo-loop.webp": "43c2ef59565d303502bc158c8b70ca2414e1a62debec3d8be99809a2ebb68630",
  "variants/adductor-uomo.webp": "eea64bf6411564c8ad8b0acd0cf93bc959d602760ac67f1e90517cf61f8c957a",
  "variants/affondi-donna-loop.webp": "4a84a005a2170015709cb39ea7682c86e10f0a82ba0079fe5287585fd195e443",
  "variants/affondi-donna.webp": "718a526c92b7b60a0e9ab70e29eaffcc75415f13a24376ae775fc0ea27f9a025",
  "variants/affondi-uomo-loop.webp": "3dd23a210dcc5187660f23893d543c913562e13e194d1a91e9906e40674e64c1",
  "variants/affondi-uomo.webp": "949ca1576090d5c72e7bc2d3d46fc1ed0b475c6ed2c96f8ddae4801d81bbe4c0",
  "variants/crunch-donna-loop.webp": "f99f2d6a060ee500e2a81cf993d73568fc18a2c12fcc785098e7417c33e3dc70",
  "variants/crunch-donna.webp": "e98f3f03c344790361f34101932f3cf2642c48659269f7e61800b5799ac28314",
  "variants/crunch-uomo-loop.webp": "b55e76fa083ee0917a59a9cae2a9d2f5ca836f77b2015256d196ae3c236191bb",
  "variants/crunch-uomo.webp": "8e2122e89f346c438f384a9067331a1dfbecf162da3632ee08a57b93b6039d11",
  "variants/curlincline-donna-loop.webp": "8bbc8158ac32c57b805b26aeaa8a0d376caa131ee2ff2311c82fa0bd7e08f551",
  "variants/curlincline-donna.webp": "572323048766cfb6b1d511c58eebd83705ff7b8065d69ad3928937b4650f85a4",
  "variants/curlincline-uomo-loop.webp": "486812b723cd841266ff1b455ea30a4950a9e72dccb4401372d7860a256f0a95",
  "variants/curlincline-uomo.webp": "be53f68f82af64cc629d9aaca0feefe6290bffd02c2aee6bfca3cbb2cb33f815",
  "variants/curlleg-donna-loop.webp": "0b50a81fc6915b792a7274c0ab12e8d8eccb8a8c0e25214aa5a0f28ca0aa904a",
  "variants/curlleg-donna.webp": "488c4f698850275e6dbee75be023c69f037fca7583136bfb3e90751035d63324",
  "variants/curlleg-uomo-loop.webp": "1148e68b264a330bccc1418e3260e6f163e08ccfbe1b3dc2ff418887800efd17",
  "variants/curlleg-uomo.webp": "a6ff5464c48a9da97c47b9a046b1d590f118e8d50cfd9ac7d7b1568be6ac50a5",
  "variants/curlstand-donna-loop.webp": "13ba76b4d372a77aec97a4b6e27cf5e2d008b59802ab318de145be7a4393b87b",
  "variants/curlstand-donna.webp": "593d00a9403fdbaebf33537de2bd60c2812b1fabfa937aaba11b36ee599ce3b3",
  "variants/curlstand-uomo-loop.webp": "4644987c328b1d5f76a81ca5f56fb21acedc6252436686133fc9d8f5584dc452",
  "variants/curlstand-uomo.webp": "c9c32ffd1d6894f0d1dc30bb47544371510092d54b345d1b0f731fdcca1a98ba",
  "variants/deadbug-donna-loop.webp": "651f762422000e901140c2288a5a796a7ce1229afa0c9970f6f2f640d446a0fc",
  "variants/deadbug-donna.webp": "557a79415b9bbfbcf0f592b82cb8cf9235533dc298b953a94688659576e5c04a",
  "variants/deadbug-uomo-loop.webp": "d1193c6e99c8167b26e0f7df5db789c8b42f87eb235eaaef889da5767ece7e54",
  "variants/deadbug-uomo.webp": "3ea640130978884b0f200f4decbbf79b9006b09e2258579afd52518c0bc87c6a",
  "variants/laterali-donna-loop.webp": "91426bb62c91bada4f37a0d07ffeaa9bbffee524cf1032eed8a617a4c9198406",
  "variants/laterali-donna.webp": "0e1cd457ca5916a5106f3a346b164504bfd06ee23543ab1f07629dd6cca9d5ea",
  "variants/laterali-uomo-loop.webp": "1cd794e7430f76b92d33654cefbca9038c827389fa8a11dd6879df7a42b0b3f4",
  "variants/laterali-uomo.webp": "12fbc37ac2b5a71a1f3a4405c1b625f51b54b61dc912dbbadaaef429dc291a4f",
  "variants/plank-donna.webp": "4a32ad85c85be7427bf14a3f369705d57c947a00196c31b10e4588cfa348891f",
  "variants/plank-uomo.webp": "296851204195994cc48f31b31bf4c57e9add201cdf9dc8e27bcfe45a2d7922ed",
  "variants/pressa-donna-loop.webp": "e1a0759f1433e2ec40f2d6c39403141e8a657cddea0ac785c568fc3c62e21a58",
  "variants/pressa-donna.webp": "0d4da252311adf8437aa514eb11c41679ff91d6c7cbb22c0108b47cf294db32f",
  "variants/pressa-uomo-loop.webp": "59f4569e9fb058d280aff5a9e2017d0166c8069df7018aa130454d0f72202d18",
  "variants/pressa-uomo.webp": "644fed681e15e55fad44103dc8c7b1207a756304fbcf111f03e723e9f9a3662c",
  "variants/pushdown-donna-loop.webp": "021c493bc02c923f5c1fcd366ae6eecfe77780b37bdb7cfb9a2e4d56eb9649ab",
  "variants/pushdown-donna.webp": "0875c24e3f64c2a38ad30c434ef70ec45944d6d1897f492b7b9909ac209240fe",
  "variants/pushdown-uomo-loop.webp": "661c66ef0296e3c15b53d80413096b558a3dda3ab8baf07147e8fea49d91d573",
  "variants/pushdown-uomo.webp": "6ec3a71943c38e41d6a7eaf3102b66f024ca15dd3dcc408606f7b79f8c90f3fc",
  "variants/rdl-donna-loop.webp": "71f38883bda28f9f852284d4f501f7fa07781436ea0c2175f3e6a56753693b8c",
  "variants/rdl-donna.webp": "b5e1fb2ceef477c0a945173087875c80c9bf178ace076ed57574fda7c1731153",
  "variants/rdl-uomo-loop.webp": "1bd4c068f87b2ccc7f080b6cd21e5c3d83a4f4f519e767d32d21be96daa78cd5",
  "variants/rdl-uomo.webp": "8f7f706d39f557594be2bd5922ad8849fba95e09f18fc578449ce3526211c44c",
  "variants/row-donna-loop.webp": "2b2c1bbfc5313919db23d7a67337c825c8e87f130367a32f386f0d3c7f3b4c25",
  "variants/row-donna.webp": "22dd6ff65f6e01296f184e0bf719dc1c48b95ffbd8843bec6b2b2020f5e026c6",
  "variants/row-uomo-loop.webp": "8fa61c6df115dae0d980db2624b19791680ebd281b492e705b3ec2cccda2753a",
  "variants/row-uomo.webp": "8f4c901514c4da79be3fb647afa4a71c1033ce187ecdedf39a3c0f356da213ba",
  "variants/side-donna.webp": "4dcf7ebaac8927929ad36ce688a5d46618bd6494ce771d2b70c7ab6b547f0894",
  "variants/side-uomo.webp": "e0f420e403b98591626d28cd11cfbb4b30f74f3f0a64f9a535067dfd78f5dfc4",
  "variants/y-donna-loop.webp": "70ffdac8f9d4deed78e138265b4ddd3bc88b6e7dbef2498053498db0d97a1865",
  "variants/y-donna.webp": "28285887f1a8d7d06750a368096248a161d7d9167a97617c6e7fb0f39e47e778",
  "variants/y-uomo-loop.webp": "8a6bde911263c7ffc1db811e1c07e55da1bffe1b09177d29c4bf66f62655e05b",
  "variants/y-uomo.webp": "40ac7740dc6ef3a9ba4f3e4ff77af9dd1aad4db4f074dc421de3898c119beb9b",
  "apple-touch-icon.png": "06af4b0a0fd0e979c6ff44123e07b66d7750332e3d9c7cb240717d7c7f0c690d",
  "stats.js": "e67666506cf22e8aff7d6e68b04bffa1cab0b82b2fd1e78b151ae3850707e6b5",
  "icons/calisthenics-180.png": "f95e0da68062fbc90f23a8502316d728c835373dd9a240419430928e048e894b",
  "icons/calisthenics-192.png": "fb189908a92467574b10fe4765b0d85e6383d82649dfc75d653241296acef591",
  "icons/calisthenics-512.png": "771a6d6d07dd35358573b6a7ec057391ba35d4787b2e65d3fd5eb3303973e767",
  "icons/calisthenics.svg": "399448f4ba5015b073ac6f25f926d8cfae1b422e26b56d1e450adafcb3345df2",
  "icons/diario-180.png": "57f4e88d3c8a9f1a026070209b4ae7a6172396b40581837a6a263305f102049f",
  "icons/diario-192.png": "ef79a4c4eb991a05d9f6a23cd4c6c773b69e9e088b815ea1073c0f704177498e",
  "icons/diario-512.png": "95045a690630112f8c485e7492bcecf95372f40d4facb4ac959c5e691a682839",
  "icons/diario.svg": "3ad4c3cfc050cccb7664fb067d373e68186d13bfb85157e2ffc9ae6c76bf3ed3",
  "icons/movimento-180.png": "a61fa71394604b62047ac6d12f760383fabd716f9a3f1512ed91d3be79994051",
  "icons/movimento-192.png": "411985b6bcfde00e7ec5f6f9402229ec557e0af1519f273925ec4c89220b9d7f",
  "icons/movimento-512.png": "e05f40e6f5f4a809d8a0cefd460094a81ce063b8c3381d189ec0ea8817a14d3c",
  "icons/movimento.svg": "5bcaaaede905099d5c1a56c20c90f687e554f49a4ea4a56bf87fea3a582a6cf2",
  "icons/performance-180.png": "cf96b0cb6944c367ee1a8cc433c70c61ef701a5d56e30de83414b9e28f8ee93c",
  "icons/performance-192.png": "67cf9a4a435a85a6ba85a8c80a9818879b0c3bb1bf050d8e7795f597d7669731",
  "icons/performance-512.png": "e6942fc8a7479b2530e893d931ee7c6a13360a62722122acfc55c19300e06f3f",
  "icons/performance.svg": "ccf84efb0d3c1ff996869e02c9fea63ae970455b5f3c5b147f334f6e54c6563c",
  "icons/premium-180.png": "7d238629f52b6fd4b22a1fb142a76e96e824d988fcd37226054a9988045e5235",
  "icons/premium-192.png": "baf32aec94d30dc409ec65a869aa67ddaa82daa4cad157daceee2b718aad6fa6",
  "icons/premium-512.png": "d5a6dcc186c79677fa6f0ceb5aecdbe6684307523d818877a48c43b1384de62a",
  "icons/premium.svg": "0607ec395ee154b6365a3dab7990380393b32cdef3746e794af7f313b1654e40",
  "calisthenics.webmanifest": "a13626b307c6ff05df06c4ebb1e77e78893340bff17b77b132dddf9616ddba83",
  "diario.webmanifest": "f879b1fd8391f381e602aa7200d65e40414dd427849328869e17901141ecbd4c",
  "movimento.webmanifest": "34ddaa98ddee0a01019fa2d88c1d14065347e784038a49e117fb4c873fa77113",
  "performance.webmanifest": "d793b51c340270353d28155dae6ceda21d061dea5d6a065e3aa2b140bc1b73ba",
  "premium.webmanifest": "63df7b73a17265e773d9fd20155169b660601aef5c5b234f810440a53fa8a5b6"
};
// Worker
const prefix = 'diario-meso:' + self.registration.scope + ':';
const cacheName = prefix + VERSION;
const paths = Object.keys(ASSETS);

// Ogni build usa una cache distinta. L'attivazione richiede tutti gli hash.
self.addEventListener('install',event=>event.waitUntil((async()=>{
  const cache=await caches.open(cacheName);
  let next=0,failure;
  async function fill(){
    while(!failure&&next<paths.length){
      const path=paths[next++];
      try{
        const response=await fetch(path,{cache:'reload'});
        if(!response.ok||response.redirected)throw Error(path);
        const hash=await crypto.subtle.digest('SHA-256',await response.clone().arrayBuffer());
        if(Array.from(new Uint8Array(hash),x=>x.toString(16).padStart(2,'0')).join('')!==ASSETS[path])throw Error(path);
        await cache.put(path,response);
      }catch(err){failure=err;}
    }
  }
  await Promise.all(Array.from({length:8},fill));
  if(failure){
    await caches.delete(cacheName);
    throw failure;
  }
})()));

self.addEventListener('activate',event=>event.waitUntil((async()=>{
  for (const name of await caches.keys()) {
    if ((name.startsWith(prefix) && name !== cacheName) ||
        (name === 'meso-diario-v3' && await caches.match(self.registration.scope,{cacheName:name})))
      await caches.delete(name);
  }
  await self.clients.claim();
})()));

self.addEventListener('message',event=>{
  if (event.data !== 'check') return;
  event.waitUntil((async()=>{
    const cache = await caches.open(cacheName);
    const present = new Set((await cache.keys()).map(r=>r.url));
    event.ports[0].postMessage(paths.every(p=>present.has(new URL(p,self.registration.scope).href)));
  })());
});

self.addEventListener('fetch',event=>{
  const request = event.request;
  if (request.method !== 'GET' || !request.url.startsWith(self.registration.scope)) return;
  const path = request.url.split('?')[0] === self.registration.scope ? 'index.html' : request;
  event.respondWith((async()=>{
    const cache = await caches.open(cacheName);
    return await cache.match(path,{ignoreSearch:true}) || fetch(request);
  })());
});
