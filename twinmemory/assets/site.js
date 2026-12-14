/* عدّل هذا السطر فقط ليظهر بريدك في كل الصفحات. إن تُرك فارغًا يظهر رابط GitHub Issues. */
var TM_EMAIL="";
document.querySelectorAll('[data-contact]').forEach(function(e){if(TM_EMAIL){var a=document.createElement('a');a.href='mailto:'+TM_EMAIL;a.textContent=TM_EMAIL;e.replaceChildren(a);}});
