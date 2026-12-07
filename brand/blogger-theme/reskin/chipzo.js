(function(){
  var $=function(s,c){return (c||document).querySelector(s)}, $$=function(s,c){return [].slice.call((c||document).querySelectorAll(s))};

  // reading progress + back to top
  var bar=$('#cz-progress'), top=$('#cz-top');
  addEventListener('scroll',function(){
    var h=document.documentElement, p=h.scrollTop/((h.scrollHeight-h.clientHeight)||1);
    if(bar)bar.style.width=(p*100)+'%';
    if(top)top.classList.toggle('show',h.scrollTop>600);
  },{passive:true});
  if(top)top.onclick=function(){scrollTo({top:0,behavior:'smooth'})};

  // hero: typing effect
  var t=$('#cz-typed');
  if(t){
    var words=['setup & hold','clock domain crossing','async FIFOs','UVM phases','metastability','timing closure','SystemVerilog assertions'],w=0,c=words[0].length,del=true;
    setTimeout(function tick(){
      var s=words[w];
      if(del){c--;if(c<0){del=false;w=(w+1)%words.length;s=words[w];c=0}}
      else{c++;if(c>s.length){del=true;setTimeout(tick,1600);return}}
      t.textContent=s.slice(0,Math.max(c,0));setTimeout(tick,del?40:85);
    },1800);
  }

  // hero: live post count
  var pc=$('#cz-count');
  if(pc){
    window.__czCount=function(d){
      var n=+d.feed.openSearch$totalResults.$t; if(!n)return; var i=0,step=Math.max(1,Math.round(n/40));
      (function up(){i=Math.min(n,i+step);pc.textContent=i;if(i<n)requestAnimationFrame(up)})();
    };
    var sc=document.createElement('script');sc.src='/feeds/posts/summary?alt=json-in-script&max-results=0&callback=__czCount';document.body.appendChild(sc);
  }

  // live counts: every [data-q] shows how many posts match that search (real numbers from the blog feed)
  var jp=0;
  function jsonp(url,cb){var n='__cz'+(jp++);window[n]=function(d){try{cb(d)}finally{delete window[n]}};
    var s=document.createElement('script');s.src=url+(url.indexOf('?')>-1?'&':'?')+'alt=json-in-script&callback='+n;document.body.appendChild(s)}
  $$('[data-q]').forEach(function(el){
    var out=$('.cz-n',el); if(!out)return;
    jsonp('/feeds/posts/summary?max-results=50&q='+encodeURIComponent(el.getAttribute('data-q')),function(d){
      var n=(d.feed.entry||[]).length; if(n>0)out.textContent=n+(n===1?' post':' posts');
    });
  });
  // recent posts list in the sidebar
  var rc=$('#cz-recent');
  if(rc)jsonp('/feeds/posts/summary?max-results=5',function(d){
    var es=d.feed.entry||[]; if(!es.length)return; rc.innerHTML='';
    es.forEach(function(e){
      var l=(e.link||[]).filter(function(x){return x.rel==='alternate'})[0]; if(!l)return;
      var li=document.createElement('li'),a=document.createElement('a');a.href=l.href;a.textContent=e.title.$t;
      var dt=new Date(e.published.$t),sm=document.createElement('small');
      sm.textContent=dt.toLocaleDateString('en-GB',{day:'numeric',month:'short',year:'numeric'});
      li.appendChild(a);li.appendChild(sm);rc.appendChild(li);
    });
  });

  // cards: use each post's own header diagram as the cover, and its first real paragraph as the summary
  $$('.cz-card').forEach(function(card,idx){
    var tpl=$('template.cz-src',card), frag=tpl&&tpl.content;
    if(frag){
      var svg=frag.querySelector('svg');
      if(svg){
        var art=svg.cloneNode(true), sfx='-cz'+idx;
        $$('[id]',art).forEach(function(el){
          var old=el.id; el.id=old+sfx;
          $$('*',art).forEach(function(n){[].slice.call(n.attributes).forEach(function(a){
            if(a.value.indexOf('url(#'+old+')')>-1)n.setAttribute(a.name,a.value.split('url(#'+old+')').join('url(#'+old+sfx+')'));
            else if(a.value==='#'+old)n.setAttribute(a.name,'#'+old+sfx);
          })});
        });
        art.setAttribute('preserveAspectRatio','xMidYMid slice');
        art.removeAttribute('width');art.removeAttribute('height');
        art.setAttribute('class','cz-art');art.setAttribute('aria-hidden','true');
        var cover=$('.cz-cover',card); cover.innerHTML=''; cover.appendChild(art); cover.classList.add('has-art');
      }
      var p=[].slice.call(frag.querySelectorAll('p')).filter(function(x){
        return !x.classList.contains('meta')&&!(x.closest&&x.closest('.toc,.cta'))&&x.textContent.trim().length>40;
      })[0];
      var li=[].slice.call(frag.querySelectorAll('li')).filter(function(x){return !(x.closest&&x.closest('.toc'))})[0];
      var text=(p&&p.textContent)||(li&&li.textContent)||'';
      if(text.trim())$('.cz-snip',card).textContent=text.trim();
      tpl.parentNode.removeChild(tpl);
    }
    var sn=$('.cz-snip',card), ti=$('h3 a',card);
    if(sn&&ti&&/^\s*Chipzo\s*·/.test(sn.textContent)){
      var s=sn.textContent.replace(/^\s*Chipzo\s*·\s*\d{4}-\d{2}-\d{2}\s*·\s*/,''), title=ti.textContent.trim(), k=s.indexOf(title);
      if(k>-1&&k<80)s=s.slice(k+title.length);
      sn.textContent=s.trim()||sn.textContent;
    }
  });
  var empty=$('#cz-empty'); if(empty&&!$('.cz-card'))empty.hidden=false;

  // reveal on scroll
  if('IntersectionObserver' in window){
    var io=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){e.target.classList.add('in');io.unobserve(e.target)}})},{threshold:.12});
    $$('.cz-reveal').forEach(function(el,i){el.style.transitionDelay=(i%3)*90+'ms';io.observe(el)});
  } else $$('.cz-reveal').forEach(function(el){el.classList.add('in')});

  // single post / page
  var art=$('#cz-article');
  if(art){
    var heroTitle=$('#cz-title'), title=heroTitle?heroTitle.textContent.trim():document.title;
    var h1=$('h1',art);
    if(h1){ if(h1.textContent.trim()===title)h1.classList.add('cz-dup'); else if(heroTitle)heroTitle.classList.add('cz-dup'); }
    var meta=$('p.meta',art); if(meta)meta.classList.add('cz-dup');

    var rt=$('#cz-readtime'); if(rt)rt.textContent=Math.max(1,Math.round((art.textContent||'').split(/\s+/).length/220))+' min read';

    $$('pre',art).forEach(function(pre){
      var b=document.createElement('button');b.className='cz-copy';b.type='button';b.textContent='copy';
      b.onclick=function(){var code=pre.cloneNode(true);var x=code.querySelector('.cz-copy');if(x)x.parentNode.removeChild(x);
        navigator.clipboard.writeText(code.textContent).then(function(){b.textContent='copied ✓';setTimeout(function(){b.textContent='copy'},1500)})};
      pre.appendChild(b);
    });

    var links=$$('.toc a',art);
    if(links.length&&'IntersectionObserver' in window){
      var obs=new IntersectionObserver(function(es){es.forEach(function(e){if(e.isIntersecting){links.forEach(function(l){l.classList.toggle('active',l.getAttribute('href')==='#'+e.target.id)})}})},{rootMargin:'-20% 0px -70% 0px'});
      $$('h2[id]',art).forEach(function(h){obs.observe(h)});
    }

    var share=$('#cz-share');
    if(share){
      var u=encodeURIComponent(location.href.split('#')[0].split('?')[0]), tt=encodeURIComponent(title);
      share.innerHTML='<span>Share</span>'+
        '<a target="_blank" rel="noopener" href="https://wa.me/?text='+tt+'%20'+u+'">WhatsApp</a>'+
        '<a target="_blank" rel="noopener" href="https://www.linkedin.com/sharing/share-offsite/?url='+u+'">LinkedIn</a>'+
        '<a target="_blank" rel="noopener" href="https://t.me/share/url?url='+u+'&text='+tt+'">Telegram</a>'+
        '<a target="_blank" rel="noopener" href="https://x.com/intent/post?url='+u+'&text='+tt+'">X</a>'+
        '<button type="button" class="cz-copylink">Copy link</button>';
      var cl=$('.cz-copylink',share);
      cl.onclick=function(){navigator.clipboard.writeText(decodeURIComponent(u)).then(function(){cl.textContent='Copied ✓';setTimeout(function(){cl.textContent='Copy link'},1500)})};
    }

    var lab=$('.cz-labels a'), rel=$('#cz-related');
    if(lab&&rel){
      window.__czRel=function(d){
        var here=location.href.split('#')[0].split('?')[0];
        var items=(d.feed.entry||[]).map(function(e){var l=(e.link||[]).filter(function(x){return x.rel==='alternate'})[0];return {t:e.title.$t,u:l&&l.href}})
          .filter(function(x){return x.u&&x.u!==here}).slice(0,3);
        if(!items.length)return;
        var g=$('#cz-related-grid');
        items.forEach(function(x){
          var a=document.createElement('a');a.className='cz-rel';a.href=x.u;
          a.innerHTML='<span class="cz-tag"></span><b></b><small>Read &#8594;</small>';
          a.querySelector('.cz-tag').textContent=lab.textContent.trim();a.querySelector('b').textContent=x.t;g.appendChild(a);
        });
        rel.hidden=false;
      };
      var s2=document.createElement('script');
      s2.src='/feeds/posts/summary/-/'+encodeURIComponent(lab.textContent.trim())+'?alt=json-in-script&max-results=6&callback=__czRel';
      document.body.appendChild(s2);
    }
  }
})();
