src=open('/home/claude/tourfinals/tf.html').read()
css=src[src.index('<style>')+7:src.index('</style>')]
extra='''
.hoje{font-size:200px;font-weight:800;color:#C6F25E;line-height:.9;letter-spacing:-8px;text-align:center;margin-top:60px;z-index:3;text-shadow:0 0 80px rgba(198,242,94,.25)}
.lines{width:920px;margin-top:40px;z-index:2;display:flex;flex-direction:column;gap:22px}
.li{display:flex;align-items:center;gap:30px;background:#12261C;border:2px solid #1f3a2b;border-radius:28px;padding:30px 38px}
.li .ic{width:70px;flex:none;display:flex;justify-content:center}
.li .tx{font-size:42px;font-weight:700;line-height:1.15}
.li .tx small{display:block;font-size:30px;font-weight:400;color:#A9BDB2;margin-top:6px}
.tk{width:920px;margin-top:30px;background:#C6F25E;color:#07130E;border-radius:28px;padding:30px 38px;text-align:center;z-index:2}
.tk .a{font-size:26px;font-weight:800;letter-spacing:8px}.tk .b{font-size:56px;font-weight:600;margin-top:4px}.tk .b b{font-weight:900}.tk .c{font-size:28px;font-weight:600;opacity:.75;margin-top:4px}
'''
pin='<svg width="52" height="52" viewBox="0 0 24 24"><path d="M12 22s7-6.2 7-12a7 7 0 1 0-14 0c0 5.8 7 12 7 12z" fill="none" stroke="#C6F25E" stroke-width="2"/><circle cx="12" cy="10" r="2.6" fill="#C6F25E"/></svg>'
cal='<svg width="52" height="52" viewBox="0 0 24 24"><rect x="3" y="5" width="18" height="16" rx="3" fill="none" stroke="#C6F25E" stroke-width="2"/><path d="M3 10h18M8 3v4M16 3v4" stroke="#C6F25E" stroke-width="2" stroke-linecap="round"/></svg>'
clk='<svg width="52" height="52" viewBox="0 0 24 24"><circle cx="12" cy="12" r="9" fill="none" stroke="#C6F25E" stroke-width="2"/><path d="M12 7v5l3 2" stroke="#C6F25E" stroke-width="2" stroke-linecap="round" fill="none"/></svg>'
trf='<svg width="52" height="52" viewBox="0 0 24 24"><path d="M7 4h10v4a5 5 0 0 1-10 0z M7 6H4a3 3 0 0 0 3 4 M17 6h3a3 3 0 0 1-3 4 M12 13v4 M8 21h8 M9 17h6" fill="none" stroke="#C6F25E" stroke-width="2" stroke-linecap="round" stroke-linejoin="round"/></svg>'
head='<div class="bar"></div><div class="glow"></div><div class="brand"><img src="ball.png">SMATCH</div>'
html=f'''<!doctype html><html><head><meta charset="utf-8"><link href="https://fonts.googleapis.com/css2?family=Poppins:wght@400;600;700;800;900&display=swap" rel="stylesheet"><style>{css}{extra}</style></head><body>
<section class="s" id="s1">{head}<div class="n">1/4</div>
 <div class="tag" style="margin-top:150px;z-index:3">TOUR FINALS · SÃO PAULO</div>
 <div class="hoje">Começa<br>hoje.</div>
 <h1 style="font-size:70px;margin-top:60px;z-index:3">Seu favorito<br><em>vai jogar?</em></h1>
 <div class="arrow">arrasta →</div>
</section>
<section class="s" id="s2">{head}<div class="n">2/4</div>
 <p class="k" style="margin-top:110px">A final do ano do circuito ITF</p>
 <h1>Só entram<br><em>as 8 melhores duplas.</em></h1>
 <div class="row"><div class="card"><div class="v">8</div><div class="l">duplas<br>masculinas</div></div><div class="card"><div class="v">8</div><div class="l">duplas<br>femininas</div></div></div>
 <div class="info"><div class="h">PRÊMIOS</div><div class="b"><b style="color:#EEF3EA;font-size:64px">US$ 138 mil</b><br>Em premiação para o evento, junto com o New Wave.</div></div>
 <div class="src">Fonte: World Tennis (ITF)</div>
</section>
<section class="s" id="s3">{head}<div class="n">3/4</div>
 <p class="k" style="margin-top:110px">Quando e onde</p>
 <h1 style="font-size:70px">Hoje até <em>5/12</em></h1>
 <div class="lines">
  <div class="li"><div class="ic">{pin}</div><div class="tx">Parque CERET<small>Jardim Anália Franco · São Paulo</small></div></div>
  <div class="li"><div class="ic">{clk}</div><div class="tx">Jogos das 12h às 22h<small>todos os dias, até 4/12</small></div></div>
  <div class="li"><div class="ic">{trf}</div><div class="tx">Finais no sábado, 5/12<small>a partir das 10h</small></div></div>
 </div>
 <div class="tk"><div class="a">INGRESSOS</div><div class="b">a partir de <b>R$ 25</b></div><div class="c">na Total Ticket</div></div>
 <div class="src">Fontes: World Tennis (ITF) e Parque CERET</div>
</section>
<section class="s" id="s4">{head}<div class="n">4/4</div>
 <p class="k" style="margin-top:100px">Acompanhe no Smatch</p>
 <h1 style="font-size:70px">Toque na ⭐<br><em>e siga a chave.</em></h1>
 <p class="sub">Placar e chave do Tour Finals até a final.</p>
 <div class="cta" style="font-size:30px;padding:18px 40px;margin-top:26px">Link na bio</div>
 <div class="p3"><div class="ph" style="--w:330px;--t:rotateY(-14deg) rotateX(6deg) rotateZ(2deg)"><span class="btn b1"></span><span class="btn b2"></span><span class="btn b3"></span><span class="btn b4"></span><div class="scr"><img src="itf-favoritos.png"></div><div class="di"></div></div></div>
</section>
</body></html>'''
open('/home/claude/tf28/tf28.html','w').write(html)
