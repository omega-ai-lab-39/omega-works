// YouTube：押すまでは画像だけ。押したら動画を読みこむ。
// いちばん新しい動画は data-yt-latest="…/data/youtube.json"（毎朝GitHubが自動で更新）。data-skip の動画（おすすめ）はとばす。
(function(){
  document.addEventListener('click',function(e){
    var b=e.target.closest&&e.target.closest('.yt-play'); if(!b) return;
    var id=b.getAttribute('data-id'); if(!id) return;
    var f=document.createElement('iframe');
    f.className='yt-frame'; f.src='https://www.youtube-nocookie.com/embed/'+id+'?autoplay=1&rel=0';
    f.title='YouTube動画'; f.allow='autoplay; encrypted-media; picture-in-picture; fullscreen'; f.allowFullscreen=true;
    b.replaceWith(f);
  });
  var boxes=document.querySelectorAll('[data-yt-latest]'); if(!boxes.length) return;
  fetch(boxes[0].getAttribute('data-yt-latest'),{cache:'no-cache'}).then(function(r){return r.json();}).then(function(d){
    boxes.forEach(function(c){
      var skip=c.getAttribute('data-skip');
      var v=(d.videos||[]).filter(function(x){return x.id!==skip;})[0]; if(!v) return;
      c.querySelector('.yt-play').setAttribute('data-id',v.id);
      c.querySelector('.yt-play img').src='https://i.ytimg.com/vi/'+v.id+'/hqdefault.jpg';
      c.querySelector('.yt-title').textContent=v.title; c.hidden=false;
    });
  }).catch(function(){});
})();
