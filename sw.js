const VERSION = '69211b36c746df5e';
const ASSETS = {
  "index.html": "5a25bdcca9b5644f6d9bb6f798f8d040ff759155cfdd26177df896d55d0e795e",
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
  "media-map.js": "afb235179b416fc82aac7753bf520f10066a536ff96bb2085676c10f4e390515",
  "media/abductor-loop.webp": "d73b9d41512499f4ffbe781d53f27148afb272312c9abc25cca4f29d2071937a",
  "media/abductor.webp": "f3275c80c0e498ccf6c3d9aa3738aa0d0a85415d694e720f0f42cec824a9f9e9",
  "media/adductor-loop.webp": "725e3ae7b8596faa867a0f25f569df65b2727294138c9f6b4d3c791ddd24dc52",
  "media/adductor.webp": "75babe049762173901c1f449a10141182dc8fdc427980e38a090e0c5c9d1764a",
  "media/affondi-loop.webp": "306d2ccee4fa784e308604ea8d8318e59b397193410e7a085df38015a802c6b1",
  "media/affondi.webp": "93713e1d88457e11e6b04c0bb3e37b38d35f59496959bb459d482b8bc074680c",
  "media/crunch-loop.webp": "0298f36e401319d6bb6e1adf798fea745c3f71ec6fd5969776f36d23ada290b6",
  "media/crunch.webp": "e883cf6114e7bb264b1cc3b0878d314c1bbf03228a82ed2e744249d1b391c28a",
  "media/curlincline-loop.webp": "76756775c37bb0dc20f203256f95c86b6aa3170896ea3ef6e28c03a621a8c6df",
  "media/curlincline.webp": "934c5aa544460be11bb680e9d19bc40a1cebb91960c814219d3eca5dc0555393",
  "media/curlleg-loop.webp": "1e9864ce0a742d321d4800057c4b0ec2c0d90b50eb5c77d40e8789792050173e",
  "media/curlleg.webp": "dd77bd6a801089144554943df9cf636a18fd399be0922eaab7ff37f8987e5159",
  "media/curlstand-loop.webp": "295688bd714d11d890728f037496ea69b55e0abe2aa900cb938ab282437d498a",
  "media/curlstand.webp": "cca341237331acb9ffd249927abecf4c31acc3771c68726dcfde64129dc5091c",
  "media/deadbug-loop.webp": "cfa632b1aa6ccb099a60b96b7ee60fd8ee27bbbc25b573e510470823629b258e",
  "media/deadbug.webp": "11709d8c2dc6e1bd7679d8d0e73768b84e807f0884cf85e974f4fad84df45303",
  "media/laterali-loop.webp": "644fb4f6762c2c845e2ac701b263d64255c44a40aaf3a025dcff983a0e476969",
  "media/laterali.webp": "1677ed0a1eb1db228f7b5488448ed4e89fe3f1584f1721f9517ddef43bdeacc3",
  "media/plank.webp": "42690e213faa79a9c6c7c3a460f5a41ffdb4a0a11a04a7e859b17f1980a4ea13",
  "media/pressa-loop.webp": "fd52e9a3b3af8370893beba90cad32da948e291528f352d6c6d32d21648dd809",
  "media/pressa.webp": "098c9b5f2d9efd2641b42facddaacd9522dff8f6aee02b7cabffb8d5e9f008d9",
  "media/pushdown-loop.webp": "367bb60c810ebf647abba44b2c6d9974cc32b5e7cf13fe8067788eb5d8934ff7",
  "media/pushdown.webp": "3697f6528bb56733839fdaa9821817fccedeba28e27d11829794c4872bd73d72",
  "media/rdl-loop.webp": "de67fd4737b6a04a2b66b16cb1579b5c6902b74cfbd147408c1fc976d27f233e",
  "media/rdl.webp": "f197778fc8e6a6ffe1e19ea597222f62039793d874f76d5879f2c9c65d93771e",
  "media/row-loop.webp": "b8ddfa7b89185d1c66efca5b03bd84437679dea34eb4227096236cdd3f3c5e06",
  "media/row.webp": "64ca3ab1bc85d0e02650ba701867d52b206edb41d96251700963aabaac7c9afb",
  "media/side.webp": "8ed23d582201ba200cae7ff2e6926140f3e7f4b82e825d7e24d13d10ea31c1d4",
  "media/y-loop.webp": "804a5f69443646bda3986e66ad000a4765170892a02e758da73550a47c27a7f6",
  "media/y.webp": "7e741c2c676ec2924d021131512f940ca12e09b5db4c703f79af020b46a0af99",
  "variants/abductor-donna-loop.webp": "f8d30a3fbdba4bbd548e7b26c5c09bd7f684498605f572bdb5e6c21bb1b8b924",
  "variants/abductor-donna.webp": "178943cc6a5a9159675ab65d5602f2bbba07e5ac67fc041a8ecdc89fc74675ae",
  "variants/abductor-uomo-loop.webp": "3c70f78ccdb62962b9bd8bcc2d7ab06a673c546293a0968a0e32c731e46341f1",
  "variants/abductor-uomo.webp": "235cf5973f0e023a72b15f06a0d732469f650605066d8ca4c17360cf52ac48ac",
  "variants/adductor-donna-loop.webp": "cef24841bf06e0addf6bddb931828c7ed126e94de6622ee8bd08f909d6cab79f",
  "variants/adductor-donna.webp": "99fff3028604c06ccb66f800fbb370a451791f720b512e3a03b513b5ac41452a",
  "variants/adductor-uomo-loop.webp": "7da3d41dc6b7145daceb5dc9f51eb85adbb7e3758ce43d85230dcc14166acf7c",
  "variants/adductor-uomo.webp": "1b9f28a4c9340b790c3d15b60fe9c7ffc7bf70c4df8aa7d4845f5378e40fbd71",
  "variants/affondi-donna-loop.webp": "7ac4ab374a8dec35169a2af79465ecbf77e82b4de0ec44a9210875707b72ce46",
  "variants/affondi-donna.webp": "e222ad7c93aa665888890e64a9c10899d9a059ed6a94e12d939a86b0d2a6832d",
  "variants/affondi-uomo-loop.webp": "1b99ab9765e4164ba32eb60d48bba1bce0a2b916c9e510eedb74dacb594d8bff",
  "variants/affondi-uomo.webp": "3cd47791a02763103a601784ccbc1c738fded69e3bdab44f84f51297e11ebcc0",
  "variants/crunch-donna-loop.webp": "0cb509c2e713d34e7cb1ecc2e51d52c307acb4bc5268b9ed9625049cb5911739",
  "variants/crunch-donna.webp": "7f1e5874ce3689df189c926bf8583ffbc5d4c064b3c7b9d8602779f6c5d658c2",
  "variants/crunch-uomo-loop.webp": "635127098adb297bd198d93c9ddabeea42f35e76a7ce6a7c2af91a64cb4b3ba0",
  "variants/crunch-uomo.webp": "49391996d2dc0a4c088e9ec289ff3c9d61f62435404d22be3c206ff90ceb2168",
  "variants/curlincline-donna-loop.webp": "894d4c8613d14186e3e1579ac216b0008195c941026f59ec01af91dfa2d9e8e2",
  "variants/curlincline-donna.webp": "412ad64ad33fd8505ea4963cb768adf6d2189b654cfa5170799c2bedccef3371",
  "variants/curlincline-uomo-loop.webp": "ebc6669374441303cb5d2923c2264e6adbb276d9acdfdadbf5ee5f968cf437dc",
  "variants/curlincline-uomo.webp": "de71cd354f053e47d288d36bf98985205c8958f64e5e32add08c0b93dc04c193",
  "variants/curlleg-donna-loop.webp": "d6d4cdf8d564d696521a7259a4b679370748b091ee8e279709e3c2feb01ab242",
  "variants/curlleg-donna.webp": "dc91ca4cdad754762639c9cc0ee290bc530abfde665fef21f37396b681353a81",
  "variants/curlleg-uomo-loop.webp": "d3524c4511df75f937651f1950dd63b3a7b74ebe533755bf963f44ff48f1ad6c",
  "variants/curlleg-uomo.webp": "f00602763b30c9ff8e4f1683a9547605490c91bb0a0c51cc09f36efc75bb237d",
  "variants/curlstand-donna-loop.webp": "536be6bf301cae8d2bf58a66984043f8ec44ef923cec2f67fa4cfdbe5d4dcb38",
  "variants/curlstand-donna.webp": "cca530bb59683ff4b999c7486bea9baf427dcee7ad8695823813e5e8514010ff",
  "variants/curlstand-uomo-loop.webp": "0f376fad24e2dfd23b6377fda83529ca11354c7e89f842babd88cded79792c5e",
  "variants/curlstand-uomo.webp": "2cc6991c63ebdd038ea87a9ca293058f7ffd0ca6c72a4d762415dad5def3a75c",
  "variants/deadbug-donna-loop.webp": "419a03a759047232881761a869adee50c847d3dbe2dac9cd33f85731461e8903",
  "variants/deadbug-donna.webp": "b5180fdb43dca78c5bfc12d78811bcb3bb3f8eafd7c570d06172cb0abe07aa91",
  "variants/deadbug-uomo-loop.webp": "f6b0614871488e6555f9d5f1117da319eafed880ef49e480928fe38d6581035f",
  "variants/deadbug-uomo.webp": "fafd6e774e20b4b62f00089bbd4eb294fb3e4874cdddb2c73523869c9fc5886c",
  "variants/laterali-donna-loop.webp": "fb0c6016d88681a9c076c85ba30be1f5c539574085ba47af584bcfab79949a85",
  "variants/laterali-donna.webp": "17892f0ff18ebde924d80cb6f8f055fc8f926fd7d75c6a6b8f171856dcca763b",
  "variants/laterali-uomo-loop.webp": "7a59a280ec8b8458b3eb99c013f08bffe3e67dc86f532120b8682f8bd4e68b04",
  "variants/laterali-uomo.webp": "cb91e103396c0540e15e7207c1cccd4f9e0450a0b271e70f76ec3bbe6c780027",
  "variants/plank-donna.webp": "b856d66efdd14ec5ba2114d7e04151afe84219ef241cf31d542bf1efa584a05e",
  "variants/plank-uomo.webp": "1a6fec34c3a229351faca3e14ddb93b162073f7fba2d2d36f8e430706db83693",
  "variants/pressa-donna-loop.webp": "1770b6dffcc4d2f6ed06cfe2f54fbb1c7b772e135ec49f16c09febc2ecf83f2e",
  "variants/pressa-donna.webp": "ca1f7d5ea7ec1afb7013343ff112b312cdca1923f10a8839ab181064af1aa9b0",
  "variants/pressa-uomo-loop.webp": "21db305d0cb2a84b81b48270f22321b22fff67ecdf1be8b1c6f23d1df4de2978",
  "variants/pressa-uomo.webp": "da38eb52b9d1b472fb9a46c2fe07efc6fc1efc60355afa03c8cc047adacad2ca",
  "variants/pushdown-donna-loop.webp": "a62705597d172058747f9d0d2a2c9c4d6a7d61c247bed508a8436aa38e4f8ce6",
  "variants/pushdown-donna.webp": "a38a6ac2d4d1142252692aba2b76bdf7689ecde466264b100bee1511ff203d9f",
  "variants/pushdown-uomo-loop.webp": "167a617d3653c6c4ee238d9d540a5fcfc4ba22d807d229fe90af55d325567873",
  "variants/pushdown-uomo.webp": "a34a6c0411da51105422663e2ed30c9f18f38c6a5f0f739b2a454554597d1ebc",
  "variants/rdl-donna-loop.webp": "f9494f87009743269f506b051a9bc4f7b50efb16f77f8a93310fd64b4d0fe6e0",
  "variants/rdl-donna.webp": "c4cca55a79a99bf9a2f17fa50174e7daabcca0880087b330b30f96e62c73fba6",
  "variants/rdl-uomo-loop.webp": "77623c1e972196cc924571e30929631ee82ccb094455653dd8e19cd0dbe40419",
  "variants/rdl-uomo.webp": "0a2bb218f0ed3b666b7c7e26c6a95040b89482c5e048c25834b0acfd878a5f2f",
  "variants/row-donna-loop.webp": "3bf6cbb6273d752e075e9237c97d95198490c0ff407b42978de3459ce35d8f53",
  "variants/row-donna.webp": "49c2149116fc47aff632233943134faafb7cdb320d42c9085159aa2e1c4c8740",
  "variants/row-uomo-loop.webp": "b35d97e7a776220534635a5bb3ff9be0e4d163ba0edcdb27fe05f14af367f3f8",
  "variants/row-uomo.webp": "b5e463fe954eb786d1a75915dc9669a33702f197e2bd45c28222244b6673742d",
  "variants/side-donna.webp": "70adf2ac4a39c42fa85024368e64c3c0a0155fde96294552c89642962fd8022a",
  "variants/side-uomo.webp": "dec7d5a939415027b1a9d23e98144a1801ea0ddaeb9d731a40f850c31bc08aa2",
  "variants/y-donna-loop.webp": "494424c51c9a42fe3269cc55508702143f77c7011afc60b49b3c4f63ec8ab967",
  "variants/y-donna.webp": "380e2374b9de93ab1b2616eee2642f15ea7a97719121a8dc78795765cdb827aa",
  "variants/y-uomo-loop.webp": "75c0e0f387a9e2ffe0d8c908f4510959b640ba6ab8534ba60b6ea04494e09d92",
  "variants/y-uomo.webp": "ec2c8a42050197cc3688caf395b175e93ac10bf1f10d266d1bec5a75f7aadaf9"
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
