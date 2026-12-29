import {init,play} from './kit.js';import './ch1.js';import './ch2.js';import './ch3.js';import './ch4.js';import './ch5.js';import './ch6.js';import {DEF,TJ} from './kit.js';DEF.sort((a,b)=>TJ.order.indexOf(a.id)-TJ.order.indexOf(b.id));
(async()=>{await init();play();window.READY=1})().catch(e=>{console.error(e.stack||e);window.ERR=String(e.stack||e)});
