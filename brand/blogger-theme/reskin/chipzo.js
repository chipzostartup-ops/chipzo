(function(){
  var $=function(s,c){return (c||document).querySelector(s)}, $$=function(s,c){return [].slice.call((c||document).querySelectorAll(s))};
  function el(tag,cls,text){var e=document.createElement(tag);if(cls)e.className=cls;if(text)e.textContent=text;return e}

  // header: menu, search, active item
  var menu=$('#cz-menu'), mt=$('#cz-menu-toggle'), sb=$('#cz-searchbar'), st=$('#cz-search-toggle');
  if(mt)mt.onclick=function(){var o=menu.classList.toggle('open');mt.setAttribute('aria-expanded',o);if(o){sb.hidden=true;st.setAttribute('aria-expanded',false)}};
  if(st)st.onclick=function(){sb.hidden=!sb.hidden;st.setAttribute('aria-expanded',!sb.hidden);if(!sb.hidden){menu.classList.remove('open');mt.setAttribute('aria-expanded',false);$('input',sb).focus()}};
  addEventListener('keydown',function(e){if(e.key==='Escape'&&menu){menu.classList.remove('open');sb.hidden=true}});
  $$('#cz-menu a').forEach(function(a){
    if(a.pathname.replace(/\/$/,'')===location.pathname.replace(/\/$/,''))a.setAttribute('aria-current','page');
  });
  var yr=$('#cz-year');if(yr)yr.textContent=new Date().getFullYear();
  var top=$('#cz-top');
  if(top){
    addEventListener('scroll',function(){top.classList.toggle('show',scrollY>700)},{passive:true});
    top.onclick=function(){scrollTo({top:0,behavior:'smooth'})};
  }

  var jp=0;
  function jsonp(url,cb){var n='__cz'+(jp++);window[n]=function(d){try{cb(d)}finally{delete window[n]}};
    var s=document.createElement('script');s.src=url+(url.indexOf('?')>-1?'&':'?')+'alt=json-in-script&callback='+n;document.body.appendChild(s)}
  function link(e){var l=(e.link||[]).filter(function(x){return x.rel==='alternate'})[0];return l&&l.href}
  function day(d){return d.toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric'})}

  // Job details are read from what the post itself says: a two-column table row
  // or a "Label: value" line. Anything the post does not say is left out.
  var KEYS=[
    ['company',/^(company( name)?|organi[sz]ation|employer)$/i,'Company'],
    ['location',/^(job )?location$|^venue$/i,'Location'],
    ['experience',/^(experience( required)?|eligibility experience)$/i,'Experience'],
    ['date',/^(walk[- ]?in date(s)?|date of walk[- ]?in|drive date|interview date)$/i,'Walk-in date'],
    ['mode',/^(work |internship )?mode$/i,'Mode'],
    ['duration',/^(internship )?duration$/i,'Duration']
  ];
  var JOB=/^(jobs|vlsi jobs|internship|internships|walk-?in|walk-?in drives|freshers|experienced)$/i;
  function facts(root){
    var out={};
    function put(k,v){
      k=k.replace(/\s+/g,' ').replace(/[:\-]\s*$/,'').trim();v=v.replace(/\s+/g,' ').trim();
      if(!v||v.length>90)return;
      KEYS.forEach(function(x){if(!out[x[0]]&&x[1].test(k))out[x[0]]=v});
    }
    $$('tr',root).forEach(function(r){var c=r.children;if(c.length===2)put(c[0].textContent,c[1].textContent)});
    $$('li,p',root).forEach(function(n){var m=/^\s*([A-Za-z][A-Za-z \-]{2,30}?)\s*:\s*(.+)$/.exec(n.textContent.split('\n')[0]);if(m)put(m[1],m[2])});
    return out;
  }
  // only unambiguous dates are compared with today
  function when(s){
    var M='jan feb mar apr may jun jul aug sep oct nov dec'.split(' '), m;
    function mk(y,mo,d){return mo<0?null:new Date(+y,mo,+d,23,59)}
    if(m=/(\d{4})-(\d{2})-(\d{2})/.exec(s))return mk(m[1],m[2]-1,m[3]);
    if(m=/(\d{1,2})(?:st|nd|rd|th)?\s+([A-Za-z]{3,9})\.?,?\s+(\d{4})/.exec(s))return mk(m[3],M.indexOf(m[2].slice(0,3).toLowerCase()),m[1]);
    if(m=/([A-Za-z]{3,9})\.?\s+(\d{1,2})(?:st|nd|rd|th)?,?\s+(\d{4})/.exec(s))return mk(m[3],M.indexOf(m[1].slice(0,3).toLowerCase()),m[2]);
    return null;
  }
  function chips(list,f,skip){
    KEYS.forEach(function(x){
      if(!f[x[0]]||x[0]===skip)return;
      var li=el('li');li.appendChild(el('b','',x[2]));li.appendChild(document.createTextNode(f[x[0]]));list.appendChild(li);
    });
  }

  // show a label link only when that label has posts, so no link leads to an empty list
  jsonp('/feeds/posts/summary?max-results=0',function(d){
    var has={};(d.feed.category||[]).forEach(function(c){has[c.term]=true});
    $$('.cz-nav a,.cz-ctas a,.cz-cats a,.cz-footer a').forEach(function(a){
      var m=/\/search\/label\/([^?#]+)/.exec(a.getAttribute('href')||'');
      if(m)a.hidden=!has[decodeURIComponent(m[1])];
    });
    $$('[data-needs-links]').forEach(function(box){box.hidden=!$$('a',box).some(function(a){return !a.hidden})});
  });

  // home page: jobs, internships and walk-ins from their labels
  $$('.cz-feed').forEach(function(box){
    var label=box.getAttribute('data-feed'), kind=box.getAttribute('data-kind');
    jsonp('/feeds/posts/default/-/'+encodeURIComponent(label)+'?max-results=6',function(d){
      var es=d.feed.entry||[];
      if(!es.length){
        return; // the section stays hidden until this label has a post
      }
      var sec=box.closest('section');if(sec)sec.hidden=false;
      es.forEach(function(e){
        var doc=new DOMParser().parseFromString((e.content||e.summary||{$t:''}).$t,'text/html');
        var f=facts(doc), card=el('article','cz-job '+kind);
        if(kind==='walkin'&&f.date){
          var w=when(f.date);
          if(w){var up=w>=new Date();card.appendChild(el('span','cz-badge'+(up?'':' past'),up?'Upcoming':'Date passed'));if(up)card.classList.add('upcoming')}
        }
        if(f.company)card.appendChild(el('span','cz-company',f.company));
        var h=el('h3'), t=el('a','',e.title.$t);t.href=link(e);h.appendChild(t);card.appendChild(h);
        var tags=(e.category||[]).map(function(c){return c.term}).filter(function(c){return c!==label&&c!=='Jobs'});
        if(kind==='job'&&tags[0])card.appendChild(el('span','cz-tag',tags[0]));
        var ul=el('ul','cz-facts-mini');chips(ul,f,'company');card.appendChild(ul);
        var foot=el('div','cz-foot');foot.appendChild(el('span','','Posted '+day(new Date(e.published.$t))));
        foot.appendChild(el('span','cz-more',kind==='walkin'?'View details':'Read more'));card.appendChild(foot);
        box.appendChild(card);
      });
    });
  });

  // sidebar: recent posts
  var rc=$('#cz-recent');
  if(rc)jsonp('/feeds/posts/summary?max-results=5',function(d){
    rc.innerHTML='';
    (d.feed.entry||[]).forEach(function(e){
      var li=el('li'),a=el('a','',e.title.$t);a.href=link(e);
      li.appendChild(a);li.appendChild(el('small','',day(new Date(e.published.$t))));rc.appendChild(li);
    });
  });

  // post cards: cover and summary from the post itself; job details for job posts
  $$('.cz-card').forEach(function(card,idx){
    var tpl=$('template.cz-src',card), frag=tpl&&tpl.content, cover=$('.cz-cover',card);
    if(!frag)return;
    var svg=frag.querySelector('svg'), img=frag.querySelector('img');
    if(svg){
      var art=svg.cloneNode(true), sfx='-cz'+idx;
      $$('[id]',art).forEach(function(n){
        var old=n.id;n.id=old+sfx;
        $$('*',art).forEach(function(x){[].slice.call(x.attributes).forEach(function(a){
          if(a.value.indexOf('url(#'+old+')')>-1)x.setAttribute(a.name,a.value.split('url(#'+old+')').join('url(#'+old+sfx+')'));
          else if(a.value==='#'+old)x.setAttribute(a.name,'#'+old+sfx);
        })});
      });
      art.setAttribute('preserveAspectRatio','xMidYMid slice');art.removeAttribute('width');art.removeAttribute('height');art.removeAttribute('style');
      cover.appendChild(art);
    } else if(img){
      var im=el('img');im.loading='lazy';im.alt='';im.src=img.getAttribute('src').replace(/\/s\d+(-c)?\//,'/w600/');cover.appendChild(im);
    } else cover.classList.add('none');

    if($$('.cz-all-labels i',card).some(function(i){return JOB.test(i.textContent.trim())}))chips($('.cz-facts-mini',card),facts(frag));

    var p=$$('p',frag).filter(function(x){return !x.classList.contains('meta')&&!x.closest('.toc,.cta')&&x.textContent.trim().length>40})[0];
    if(p){
      var text=p.textContent.trim(), title=$('h3 a',card).textContent.trim();
      text=text.replace(/^Chipzo\s*·\s*\d{4}-\d{2}-\d{2}\s*·\s*/,'');
      if(text.indexOf(title)===0)text=text.slice(title.length).trim();
      if(text)$('.cz-snip',card).textContent=text.slice(0,220);
    }
    tpl.parentNode.removeChild(tpl);
  });
  var empty=$('#cz-empty');if(empty&&!$('.cz-card'))empty.hidden=false;

  // single post / page
  var art=$('#cz-article');
  if(!art)return;
  var heading=$('#cz-title'), title=heading.textContent.trim();
  var h1=$('h1',art);if(h1&&h1.textContent.trim()===title)h1.classList.add('cz-dup');
  var meta=$('p.meta',art);if(meta)meta.classList.add('cz-dup');
  var rt=$('#cz-readtime');if(rt)rt.textContent=Math.max(1,Math.round(art.textContent.split(/\s+/).length/220))+' min read';

  $$('img',art).forEach(function(i,n){if(n>0)i.loading='lazy';if(!i.alt)i.alt=title});
  $$('table',art).forEach(function(t){
    if(t.classList.contains('tr-caption-container'))return;
    var w=el('div','cz-table');t.parentNode.insertBefore(w,t);w.appendChild(t);
  });
  $$('a',art).forEach(function(a){if(/^\s*apply(\s+(now|online|here|link))?\s*[»>→]*\s*$/i.test(a.textContent))a.classList.add('cz-apply')});
  $$('h2',art).forEach(function(h){
    if(!/faq|frequently asked/i.test(h.textContent))return;
    for(var n=h.nextElementSibling;n&&n.tagName!=='H2';n=n.nextElementSibling)if(n.tagName==='H3')n.classList.add('faq-q');
  });

  var labels=$$('.cz-labels a').map(function(a){return a.textContent.trim()});
  if(labels.some(function(l){return JOB.test(l)})){
    var f=facts(art), box=$('#cz-facts');
    KEYS.forEach(function(x){
      if(!f[x[0]])return;
      var d=el('div');d.appendChild(el('dt','',x[2]));d.appendChild(el('dd','',f[x[0]]));box.appendChild(d);box.hidden=false;
    });
  }

  $$('pre',art).forEach(function(pre){
    var b=el('button','cz-copy','Copy');b.type='button';
    b.onclick=function(){var c=pre.cloneNode(true),x=c.querySelector('.cz-copy');if(x)c.removeChild(x);
      navigator.clipboard.writeText(c.textContent).then(function(){b.textContent='Copied';setTimeout(function(){b.textContent='Copy'},1500)})};
    pre.appendChild(b);
  });

  // in-article ad slot moves to the middle heading, only if the owner added a gadget to it
  var mid=$('#cz-ad-article'), hs=$$('h2',art);
  if(mid&&$('.widget',mid)&&hs.length>2&&!$('iframe',mid)){var at=hs[Math.floor(hs.length/2)];at.parentNode.insertBefore(mid,at)}
  var after=$('#cz-ad-after'), share=$('#cz-share');
  if(after&&share&&$('.widget',after)&&!$('iframe',after))share.parentNode.insertBefore(after,share);

  if(share){
    var url=location.href.split('#')[0].split('?')[0], u=encodeURIComponent(url), tt=encodeURIComponent(title);
    share.innerHTML='<span>Share</span>'+
      '<a target="_blank" rel="noopener" href="https://wa.me/?text='+tt+'%20'+u+'">WhatsApp</a>'+
      '<a target="_blank" rel="noopener" href="https://www.linkedin.com/sharing/share-offsite/?url='+u+'">LinkedIn</a>'+
      '<a target="_blank" rel="noopener" href="https://t.me/share/url?url='+u+'&text='+tt+'">Telegram</a>'+
      '<a target="_blank" rel="noopener" href="https://x.com/intent/post?url='+u+'&text='+tt+'">X</a>'+
      '<button type="button">Copy link</button>';
    var cl=$('button',share);
    cl.onclick=function(){navigator.clipboard.writeText(url).then(function(){cl.textContent='Copied';setTimeout(function(){cl.textContent='Copy link'},1500)})};
  }

  var rel=$('#cz-related');
  if(labels[0]&&rel)jsonp('/feeds/posts/summary/-/'+encodeURIComponent(labels[0])+'?max-results=6',function(d){
    var here=location.pathname;
    (d.feed.entry||[]).filter(function(e){return link(e)&&link(e).indexOf(here)<0}).slice(0,3).forEach(function(e){
      var a=el('a','cz-rel',e.title.$t);a.href=link(e);$('#cz-related-grid').appendChild(a);rel.hidden=false;
    });
  });
})();
