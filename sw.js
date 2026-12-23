const VERSION = 'a9800af9de53dfbb';
const ASSETS = {
  "index.html": "0591d33b624dea3c4ae8231f06fc373ce4d81c632d4a40f38af20bde2a2324b4",
  "archive.js": "d16538973e3dcfdfbae6875fa71c1c30a260c443d164bb87de6767f46a5312ef",
  "manifest.webmanifest": "b0ce75741f352ae42f24c965472acaaa1f6105d44773c7f7ebd1235e812901cf",
  "icon-192.png": "384710dcd7de3aa1f595223ab914c597d8559fde7fd217be4546512db937e0a9",
  "icon-512.png": "deac99ce6532880533bbd424b9abfbc7ac887cf0a0bdbe440831e41cde5a4cb5",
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
  "media-map.js": "70e9d8a5adab172a89c187b115ab0e1ee5bba50479d06b4dce6fef62f85fcb82",
  "media/abductor-loop.webp": "449d4b8284dd23e57cfacd3006a9ce06c009ca1969555a5f07a688cb3d4ec829",
  "media/abductor.webp": "f3275c80c0e498ccf6c3d9aa3738aa0d0a85415d694e720f0f42cec824a9f9e9",
  "media/adductor-loop.webp": "98c1cd05b11258cc3303d8299a34281a11446042cee90c1e7807c2c67e3efb21",
  "media/adductor.webp": "75babe049762173901c1f449a10141182dc8fdc427980e38a090e0c5c9d1764a",
  "media/affondi-loop.webp": "1a8d696e9bc4b44c6273ba7ee641ca6b4225da4b9f82987cdc8391b2fd78a0b7",
  "media/affondi.webp": "93713e1d88457e11e6b04c0bb3e37b38d35f59496959bb459d482b8bc074680c",
  "media/crunch-loop.webp": "cf15e3d6d6ec707bc4686dfb39aef60799be90f21ecf9e0c3fb82d1f694dae3d",
  "media/crunch.webp": "e883cf6114e7bb264b1cc3b0878d314c1bbf03228a82ed2e744249d1b391c28a",
  "media/curlincline-loop.webp": "f5295f124cd06e34655c259cb0a2a7442fc84303e03ccdf9dca3d3141d50ac71",
  "media/curlincline.webp": "934c5aa544460be11bb680e9d19bc40a1cebb91960c814219d3eca5dc0555393",
  "media/curlleg-loop.webp": "5c8cca25c5f4410ab39f59de0da3872e20c051c17184f1ec683e0207a97d93ee",
  "media/curlleg.webp": "dd77bd6a801089144554943df9cf636a18fd399be0922eaab7ff37f8987e5159",
  "media/curlstand-loop.webp": "f6cc33e7f0492dff364603ec37ce5b0b71756500fb700b6eca9f2bd23f5a5e2a",
  "media/curlstand.webp": "cca341237331acb9ffd249927abecf4c31acc3771c68726dcfde64129dc5091c",
  "media/deadbug-loop.webp": "b1f0486561f3bad355a8b886896812254487550714532f1585a5e9517d637ea9",
  "media/deadbug.webp": "11709d8c2dc6e1bd7679d8d0e73768b84e807f0884cf85e974f4fad84df45303",
  "media/laterali-loop.webp": "199933718e6038a0c145f5da1d805c8060f89b8c8d41df33de48f642903e833a",
  "media/laterali.webp": "1677ed0a1eb1db228f7b5488448ed4e89fe3f1584f1721f9517ddef43bdeacc3",
  "media/plank.webp": "42690e213faa79a9c6c7c3a460f5a41ffdb4a0a11a04a7e859b17f1980a4ea13",
  "media/pressa-loop.webp": "959ee5277e7d59467651cdc364f5725ce6d39d6d4fcf639ee19dc3a2111603bc",
  "media/pressa.webp": "098c9b5f2d9efd2641b42facddaacd9522dff8f6aee02b7cabffb8d5e9f008d9",
  "media/pushdown-loop.webp": "c63134e5221a289e36a90130f632780139445f1a88fb1e979d459b3dcbeb38ef",
  "media/pushdown.webp": "3697f6528bb56733839fdaa9821817fccedeba28e27d11829794c4872bd73d72",
  "media/rdl-loop.webp": "f965c48372336cf4d9e9afdbb20565e5425b4f43170c600df1f58dc1c30b7fbe",
  "media/rdl.webp": "f197778fc8e6a6ffe1e19ea597222f62039793d874f76d5879f2c9c65d93771e",
  "media/row-loop.webp": "eb9ad9d4853c9e10790742a78bdafb67c9250479934cda51e1a7be686ef6ef8e",
  "media/row.webp": "64ca3ab1bc85d0e02650ba701867d52b206edb41d96251700963aabaac7c9afb",
  "media/side.webp": "8ed23d582201ba200cae7ff2e6926140f3e7f4b82e825d7e24d13d10ea31c1d4",
  "media/y-loop.webp": "26619e66ca0ae87ad8771141522387dadc908054c0fc82a848af3315a859acd3",
  "media/y.webp": "7e741c2c676ec2924d021131512f940ca12e09b5db4c703f79af020b46a0af99",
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
  "variants/y-donna-loop.webp": "68337826303b35c311358745699c5f14f94afd00b1975af2aa04b749766df3fc",
  "variants/y-donna.webp": "5ea0d05484e67352e6384458cfa0580ff834dd386259d1870e46ce24fff5324c",
  "variants/y-uomo-loop.webp": "8947765a83ac02b97047841c38d02ec62f412696ca66d87209b294d819b16d55",
  "variants/y-uomo.webp": "249e3a6ad201c59060442017af32d1b3931e4dead0c30815ca008eeee05cd0c8"
};
// Worker
const prefix = 'diario-meso:' + self.registration.scope + ':';
const cacheName = prefix + VERSION;
const paths = Object.keys(ASSETS);

self.addEventListener('install',event=>event.waitUntil((async()=>{
  const files = await Promise.all(paths.map(async path=>{
    const response = await fetch(path,{cache:'reload'});
    if (!response.ok || response.redirected) throw Error(path);
    const hash = await crypto.subtle.digest('SHA-256',await response.clone().arrayBuffer());
    if (Array.from(new Uint8Array(hash),x=>x.toString(16).padStart(2,'0')).join('') !== ASSETS[path])
      throw Error(path);
    return [path,response];
  }));
  const cache = await caches.open(cacheName);
  await Promise.all(files.map(([path,response])=>cache.put(path,response)));
  // Attendi la chiusura dei client della versione precedente.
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
    const present = await Promise.all(paths.map(path=>cache.match(path)));
    event.ports[0].postMessage(present.every(Boolean));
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
