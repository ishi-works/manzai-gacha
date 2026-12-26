{
const ST=["1回戦","2回戦","3回戦","準々決勝","準決勝","決勝","最終決戦","優勝"];
const STS=["1回","2回","3回","準々","準決","決勝","最終","優勝"];
const FUN=[["エントリー",12663],["3回戦",400],["準々決勝",120],["準決勝",30],["決勝",10],["優勝",1]];
const GATE=[["NSC大阪",26,{kake:6}],["NSC東京",20,{hana:5}],["ほかの事務所の養成所",18,{kake:3}],["大学のお笑いサークル",16,{neta:6}],["フリー・地下ライブ",20,{kon:10}]];
const HOME=[["大阪",22,{kake:4}],["関西のほか",12,{kake:2}],["東京",20,{hana:3}],["首都圏のほか",14,{}],["地方",32,{kon:6}]];
const MEET=["幼なじみ","養成所の同期","サークルの先輩後輩","相方募集の掲示板","バイト先の同僚","兄弟"];
const NA=["からし","真空","ぬるま湯","深夜","メガネ","さざなみ","月曜","ガラス","まんじゅう","ボイラー","うすしお","午後","極楽","雨上がりの","ネオン","畳","かたつむり","ハイエナ","とんかつ","おととい"];
const NB=["電車","警察","工務店","銀行","商店","通信","ホテル","パーク","クラブ","サーカス","兄弟","団地","ステーション","劇場","探偵団","マシーン","研究所","大臣"];
const PLAN=[
  ["neta","ネタを書きまくる","ネタ力が伸びる"],
  ["stage","劇場に出まくる","掛け合いと度胸が伸びる"],
  ["work","バイトを増やす","お金が増えるが伸びは小さい"],
  ["sns","SNS・動画に力を入れる","華と知名度が伸びる"]];

const R=Math.random;
const pick=a=>a[Math.floor(R()*a.length)];
const wpick=a=>{let t=a.reduce((s,x)=>s+x[1],0)*R();for(const x of a){if((t-=x[1])<0)return x}return a[a.length-1]};
const gauss=()=>{let u=0,v=0;while(!u)u=R();v=R();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v)};
const clamp=(v,a,b)=>Math.max(a,Math.min(b,v));
const esc=s=>String(s).replace(/[&<>"']/g,c=>({"&":"&amp;","<":"&lt;",">":"&gt;",'"':"&quot;","'":"&#39;"}[c]));
const $=id=>document.getElementById(id);

/* ---------- engine ---------- */
function roll(){
  const g=wpick(GATE),h=wpick(HOME);
  const st={neta:1+Math.floor(R()*5),kake:1+Math.floor(R()*5),hana:1+Math.floor(R()*5)};
  const s={name:pick(NA)+pick(NB),gate:g[0],home:h[0],meet:pick(MEET),age:18+Math.floor(R()*R()*13),
    stars:st,money:Math.round(-10+R()*60),fame:0,kon:60+Math.floor(R()*25),year:0,res:[],log:[],over:"",best:-1,love:0,kids:0,pend:null};
  for(const k of ["neta","kake","hana"])s[k]=19.7+st[k]*8.8+Math.round(R()*6);
  for(const b of [g[2],h[2]])for(const k in b)s[k]+=b[k];
  s.kon=clamp(s.kon,0,100);
  return s;
}
const grow=(s,k,n)=>{s[k]=clamp(s[k]+.46*n*(1-s[k]/115),0,100)};
function skill(s){
  const y=s.year, ripe=Math.min(y,10)*.3;
  return s.neta*.42+s.kake*.36+s.hana*.22+ripe+s.fame*.02;
}
const TH=[56.4,70.5,74.1,83.1,86.3,91,93];
/* chance a combo stops entering after a year that ended at this round (shaped on real M-1 re-entry rates) */
const QUIT=[.48,.26,.19,.11,.09];
const QUITT=["相方から「もう辞めよう」と言われた。コンビを解散した。","話し合って、コンビを解散した。","相方が就職を決めた。コンビを解散した。","別々の道を行くことにした。コンビを解散した。"];
/* 12月に持っていくネタ: 安定 narrows the swing of the day, 勝負 widens it and costs やる気 when it flops */
const STYLE={
  safe:{n:"安定ネタ",d:"ブレが小さく、実力どおり。大負けしない",sd:3.5,mu:2.5},
  usual:{n:"いつものネタ",d:"ふつう",sd:7,mu:0},
  bet:{n:"勝負ネタ",d:"大ウケか大スベリ。スベるとやる気が大きく下がる",sd:9.5,mu:-4,flop:8}};
const parts=s=>({neta:s.neta*.42,kake:s.kake*.36,hana:s.hana*.22,year:Math.min(s.year,10)*.3,fame:s.fame*.02});
function contest(s){
  const st=STYLE[s.style]||STYLE.usual;
  const base=skill(s)-(s.tired?3:0),form=st.mu+gauss()*st.sd,sk=base+form;let lv=0;const tag=[];
  if(st.flop&&form<-st.sd){s.kon-=st.flop;s.flopped=1}else s.flopped=0;
  for(let r=0;r<5;r++){
    const sc=sk+gauss()*4;
    if(sc>=TH[r])lv=r+1;else break;
  }
  if(lv===4&&R()<.05){lv=5;tag.push("敗者復活")}
  if(lv===5){
    if(sk+gauss()*4>=TH[5]){lv=6;if(sk+gauss()*4>=TH[6]&&R()<.53)lv=7}
  }
  s.lastC={base,form,lv,style:s.style||"usual",p:parts(s),tired:!!s.tired};
  return {lv,tag,base,form};
}
/* what the current strength usually reaches, for the HUD */
function rank(s){const b=skill(s);let r=0;while(r<5&&b>=TH[r])r++;return r}
const SKL={neta:"ネタ力",kake:"掛け合い",hana:"華"};
function weakest(s){return ["neta","kake","hana"].sort((a,b)=>s[a]-s[b])[0]}
const g2=(s,a,b,n1,n2)=>{grow(s,a,n1);if(b)grow(s,b,n2)};
/* 芸人としての出来事 */
const GEV=[
  {w:s=>9,t:"劇場の出番が増えた。",f:s=>g2(s,"kake",0,3)},
  {w:s=>7,t:"先輩に毎晩飲みに連れて行かれた。財布は軽く、心は少し温かい。",f:s=>{s.money-=8;s.kon+=4}},
  {w:s=>s.neta<45?11:3,t:"新ネタが劇場で一度も笑いを取れなかった。",f:s=>{s.kon-=8;g2(s,"neta",0,2)}},
  {w:s=>s.year>2?6:1,t:"単独ライブを開いた。客席は半分。でも新ネタが3本できた。",f:s=>{g2(s,"neta",0,4);s.money-=6}},
  {w:s=>3+s.hana/12,t:"ネタ動画がバズって、再生数が100万回を超えた。",f:s=>{s.fame+=12;g2(s,"hana",0,4)}},
  {w:s=>s.fame>15?7:1,t:"深夜のネタ番組に出られた。",f:s=>{s.fame+=8;s.money+=6;s.kon+=6}},
  {w:s=>5,t:"地方の営業で、ショッピングモールの特設ステージに立った。",f:s=>{s.money+=6;g2(s,"kake",0,2)}},
  {w:s=>5,t:"作家さんにネタを見てもらい、ボロボロに直された。",f:s=>{g2(s,"neta",0,5);s.kon-=3}},
  {w:s=>s.kake>50?9:2,t:"劇場のランクが一つ上がった。",f:s=>{g2(s,"kake",0,3);s.kon+=8;s.fame+=3}},
  {w:s=>4,t:"漫才の型を変えてみた。しっくりきた。",f:s=>g2(s,"neta","hana",3,3)},
  {w:s=>s.year<4?7:2,t:"同期が次々と辞めていった。",f:s=>{s.kon-=6}},
  {w:s=>s.fame>8?5:1,t:"ラジオのゲストに呼ばれ、フリートークが好評だった。",f:s=>{g2(s,"hana",0,3);s.fame+=4}},
  {w:s=>4,t:"コントの大会にも出てみたら、準決勝まで進んだ。",f:s=>{g2(s,"kake",0,2);s.fame+=3;s.kon+=5}},
  {w:s=>5,t:"先輩の単独ライブで前説を任された。",f:s=>{g2(s,"kake",0,2);s.kon+=2}},
  {w:s=>s.fame>12?5:1,t:"ドッキリ番組の仕掛けられ役に呼ばれた。リアクションが好評。",f:s=>{s.fame+=6;s.money+=5}},
  {w:s=>4,t:"営業先の客が3人だった。そのうち1人は店長だった。",f:s=>{s.kon-=4;g2(s,"kake",0,2)}},
  {w:s=>s.year>4?5:1,t:"後輩に「あのネタ、めっちゃ好きです」と言われた。",f:s=>{s.kon+=5}},
  {w:s=>s.hana>45?6:2,t:"劇場の大喜利イベントで優勝した。",f:s=>{g2(s,"hana",0,2);s.kon+=4}},
  {w:s=>s.kake<40?7:2,t:"本番中に相方がセリフを飛ばした。客席は静まり返った。",f:s=>{s.kon-=4}},
  {w:s=>s.year>3?4:1,t:"ベテラン漫才師に楽屋で声をかけられ、間の取り方を教わった。",f:s=>g2(s,"neta","kake",3,3)},
  {w:s=>s.fame>5?5:1,t:"初めてファンレターが届いた。",f:s=>{s.kon+=8}},
  {w:s=>s.fame>20?4:0,t:"ネットでの何気ない発言が炎上した。",f:s=>{s.fame+=3;s.kon-=10}},
  {w:s=>s.hana>55?3:0,t:"CMのオーディションに受かった。",f:s=>{s.money+=20;s.fame+=6}},
  {w:s=>3,t:"ネタ合わせ中に、新しいツッコミのフレーズが生まれた。",f:s=>g2(s,"kake","hana",3,2)}];
/* 人生の出来事 */
const LEV=[
  {w:s=>5,t:"バイト先が閉店した。",f:s=>{s.money-=15;s.kon-=4}},
  {w:s=>s.money<0?6:2,t:"家賃を3か月滞納して、風呂なしのアパートに引っ越した。",f:s=>{s.money+=8;s.kon-=5}},
  {w:s=>4,t:"親から「いつまで続けるの」と電話が来た。",f:s=>{s.kon-=6;s.money+=8}},
  {w:s=>!s.love?6:0,t:"恋人ができた。ライブに毎回来てくれる。",f:s=>{s.love=1;s.kon+=8}},
  {w:s=>s.love===1?4:0,t:"恋人にフラれた。失恋を漫才にしたら、少しウケた。",f:s=>{s.love=0;s.kon-=8;g2(s,"neta",0,3)}},
  {w:s=>s.love===2&&s.kids<3?4:0,t:"子どもが生まれた。おむつ代のために、もっと頑張らないと。",f:s=>{s.kids++;s.money-=12;s.kon+=10}},
  {w:s=>s.year>4&&!s.pmar?4:0,t:"相方が結婚した。ご祝儀で財布が空になった。",f:s=>{s.pmar=1;s.money-=5;s.kon+=2}},
  {w:s=>3,t:"宝くじで3,000円当たった。焼肉に消えた。",f:s=>{s.kon+=2}},
  {w:s=>3,t:"無理がたたって入院した。病室でネタを10本書いた。",f:s=>{s.money-=10;s.kon-=3;g2(s,"neta",0,2)}},
  {w:s=>s.fame>10?4:1,t:"地元の夏祭りに呼ばれた。凱旋ステージは大盛り上がり。",f:s=>{s.kon+=6;s.money+=3}},
  {w:s=>s.money<0?4:1,t:"実家から仕送りと段ボールいっぱいの野菜が届いた。",f:s=>{s.money+=15;s.kon+=2}},
  {w:s=>4,t:"同級生の結婚式で余興をした。新郎の上司に名刺をもらった。",f:s=>{s.money-=3;g2(s,"hana",0,2);s.kon+=2}},
  {w:s=>3,t:"引っ越した部屋で毎晩物音がする。怪談のネタができた。",f:s=>g2(s,"neta",0,3)},
  {w:s=>3,t:"相方とルームシェアを始めた。生活のすべてがネタ合わせになった。",f:s=>g2(s,"kake",0,4)},
  {w:s=>3,t:"スマホを落として、先輩の連絡先が全部消えた。",f:s=>{s.kon-=2}},
  {w:s=>4,t:"コンビニの夜勤で、常連さんにネタを見てもらうのが日課になった。",f:s=>g2(s,"neta",0,2)},
  {w:s=>s.year>6?3:0,t:"祖母が「テレビに出るまで死なれへん」と言っている。",f:s=>{s.kon+=5}}];
/* 分かれ道（2択） */
const CH=[
  {w:s=>s.kon<55?7:3,t:"相方と大ゲンカした。どうする？",o:[
    ["自分から謝る",s=>{s.kon+=5;return "先に謝ったら、相方も謝ってきた。帰りにラーメンをおごった。"}],
    ["本音でぶつかる",s=>{if(s.kake+gauss()*6>=45){g2(s,"neta",0,5);s.kon-=4;return "掛け合いを重ねてきた二人だから、本音も漫才になった。朝まで言い合い、翌日ネタが一段よくなった。"}s.kon-=15;return "まだ掛け合いが噛み合わない二人には、本音は重すぎた。しばらく口をきいていない。"}]]},
  {w:s=>s.year>2&&s.year<11?4:0,t:"バイト先の店長に「社員にならないか」と誘われた。",o:[
    ["芸人を続ける",s=>{s.kon+=5;return "「夢、応援してるよ」と言われた。"}],
    ["社員になって両立する",s=>{s.money+=35;s.kon-=10;s.job=1;return "給料は安定したが、ネタを書く時間が減った。"}]]},
  {w:s=>s.year>3?3:0,t:"別の事務所から移籍の誘いが来た。",o:[
    ["移籍する",s=>{if(s.kake+s.fame/2+gauss()*6>=55){s.fame+=8;g2(s,"kake",0,3);return "劇場で鍛えた掛け合いが評価され、新しい事務所で出番が倍になった。"}s.kon-=8;return "新しい事務所で見せられる武器がまだなく、出番は増えなかった。"}],
    ["今の事務所に残る",s=>{s.kon+=3;return "マネージャーが少しだけ優しくなった。"}]]},
  {w:s=>s.year>1&&s.year<7&&s.best<3&&!s.renamed?3:0,t:"「コンビ名が覚えにくい」と言われた。変える？",o:[
    ["変える",s=>{const o=s.name;s.name=pick(NA)+pick(NB);s.renamed=1;g2(s,"hana",0,3);return "「"+o+"」から「"+s.name+"」に改名した。"}],
    ["変えない",s=>{s.kon+=2;return "名前を覚えてもらうまで、やり続けるしかない。"}]]},
  {w:s=>s.fame>10?4:0,t:"大物の先輩から番組の密着ロケに誘われた。ただし大会の時期と重なる。",o:[
    ["ロケに行く",s=>{s.fame+=10;s.money+=15;s.tired=1;return "番組は好評。でも今年はネタ合わせが足りない。"}],
    ["ネタに集中する",s=>{g2(s,"neta",0,3);return "丁重に断った。先輩は「ええやん」と笑っていた。"}]]},
  {w:s=>s.money<-30?8:0,t:"借金が膨らんでいる。どうする？",o:[
    ["実家に頭を下げる",s=>{s.money+=30;s.kon-=6;return "父は黙って振り込んでくれた。"}],
    ["夜勤を増やす",s=>{s.money+=20;grow(s,"neta",-2);return "昼は劇場、夜は倉庫。ネタを考える時間がない。"}]]},
  {w:s=>s.love===1&&s.year>3?5:0,t:"恋人に「そろそろ将来のこと、考えてる？」と聞かれた。",o:[
    ["結婚する",s=>{s.love=2;s.kon+=6;s.money-=10;return "結婚した。式の司会は同期がやってくれた。"}],
    ["もう少し待ってもらう",s=>{if(s.best<3&&s.money<10){s.love=0;s.kon-=8;return "結果もお金もない。待ってもらえなかった。"}return (s.best>=3?"準々決勝まで行けた実績を信じてくれた。":"貯金があるのが効いた。")+"「グランプリの決勝に出たらね」と言われた。"}]]},
  {w:s=>s.year>5&&s.kon<60?3:0,t:"相方が「ピンでやってみたい」と言い出した。",o:[
    ["説得する",s=>{if(s.best>=3||s.kon+gauss()*8>=40){s.kon+=5;return (s.best>=3?"「準々決勝のあの感じ、もう一回やろうや」。":"")+"居酒屋で3時間話した。「もう1年だけやろう」と決まった。"}s.split=1;return "大会で結果が出ていない今、相方の決意は固かった。"}],
    ["好きにさせる",s=>{s.split=1;return "笑って送り出した。"}]]},
  {w:s=>s.kake>55?3:0,t:"劇場の若手ユニットのメンバーに選ばれた。",o:[
    ["ユニットに入る",s=>{s.fame+=6;g2(s,"kake",0,3);s.money-=3;return "毎週の公演で顔と名前が売れてきた。"}],
    ["漫才に集中する",s=>{g2(s,"neta",0,4);return "その分、ネタ作りに打ち込んだ。"}]]},
  {w:s=>!s.moved&&s.year>2&&s.year<11&&!/東京|首都圏/.test(s.home+s.gate)?4:0,t:"東京に拠点を移すか、迷っている。",o:[
    ["上京する",s=>{s.moved=1;g2(s,"hana",0,3);s.fame+=4;s.money-=15;s.kon+=4;return "新幹線で東京へ。家賃の高さに震えた。"}],
    ["地元の劇場に残る",s=>{s.moved=1;g2(s,"kake",0,4);return "地元の劇場で看板を目指すことにした。"}]]},
  {w:s=>!s.yt&&s.year>1?3:0,t:"YouTubeチャンネルを始めるか、相方と相談した。",o:[
    ["始める",s=>{s.yt=1;if(s.hana+s.fame/2+gauss()*6>=58){s.fame+=15;s.money+=20;return "華のある二人の企画が当たり、登録者が10万人を超えた。"}s.kon-=4;return "画面映えする華がまだ足りず、再生数は2桁から動かない。"}],
    ["やめておく",s=>{g2(s,"neta",0,2);return "その時間でネタを書くことにした。"}]]},
  {w:s=>3,t:"今年のネタの方向性を決める。",o:[
    ["王道のしゃべくり漫才",s=>{g2(s,"kake",0,4);return "テンポを磨き上げた。"}],
    ["変わった設定で勝負",s=>{if(s.neta+gauss()*6>=48){g2(s,"neta","hana",5,2);return "書き込んできたネタ力で、誰も見たことのない設定が生まれた。"}s.kon-=4;return "ネタ力が追いつかず、設定に凝りすぎて誰にも伝わらなかった。"}]]},
  {w:s=>s.year===14?30:0,t:"来年はラストイヤー。どう向き合う？",o:[
    ["すべてを懸ける",s=>{g2(s,"neta","kake",5,5);s.money-=20;s.kon+=10;return "バイトを辞め、ネタ合わせだけの1年にすると決めた。"}],
    ["いつも通りにやる",s=>{s.kon+=5;return "特別なことはしない。いつもの漫才を信じる。"}]]}];
const AFTER={
  win:["冠番組が始まり、年末の特番の顔になった。","全国ツアーは全公演が完売した。","地元の駅に記念のパネルが飾られた。"],
  final:["決勝の翌日からテレビの仕事が途切れなくなった。","バラエティのひな壇の常連になった。","劇場の看板コンビとして、毎日漫才を続けた。"],
  last:["大会を卒業しても、劇場で漫才を続けている。","若手の大会の審査員を頼まれるようになった。","40歳を過ぎて、営業の仕事が一番の稼ぎになった。"],
  split:["放送作家になり、後輩のネタを直している。","地元に戻って家業を継いだ。宴会の挨拶だけは誰にも負けない。","会社員になった。忘年会の出し物は毎年大ウケ。","ピン芸人として再出発した。","YouTuberとして食べていけるようになった。","俳優の仕事が増え、ドラマに出ている。"]};
/* which yearly plan each event belongs to: the plan you choose makes its events far more likely */
const TAGS=[[/劇場の出番|劇場で一度|劇場のランク|コントの大会|前説|営業先の客|セリフを飛ばし|大喜利|ベテラン漫才師|地方の営業/,"stage"],[/単独ライブ|作家さん|漫才の型|ツッコミのフレーズ|劇場で一度|物音|常連さんにネタ/,"neta"],[/バズ|ラジオ|炎上|ドッキリ|深夜のネタ番組|CMの|ファンレター/,"sns"],[/バイト先|夜勤|家賃|仕送り|宝くじ/,"work"]];
for(const e of GEV.concat(LEV))e.p=TAGS.filter(t=>t[0].test(e.t)).map(t=>t[1]);
/* the plan an event belongs to pulls by how many months went to it */
function evPick(pool,s){const A=s.alloc;const p=pool.map(e=>[e,e.w(s)*(e.p.length?(A?.35+3.15*Math.max(...e.p.map(t=>(A[t]||0)/12)):(e.p.includes(s.plan)?3.5:.35)):1)]).filter(x=>x[1]>0);return wpick(p)[0]}
/* a year is 12 months shared out between the four activities; a little diminishing, so spreading pays off slightly */
const ACT={neta:"ネタ",stage:"劇場",work:"バイト",sns:"SNS"};
const share=(A,k)=>Math.pow((A[k]||0)/12,.8);
function allocGrow(t,A){grow(t,"neta",4*share(A,"neta")-A.work/12);grow(t,"kake",4*share(A,"stage"));grow(t,"hana",share(A,"stage")+3*share(A,"sns"))}
const allocMoney=(s,A)=>(-8*A.neta-6*A.stage+24*A.work-4*A.sns)/12-8-(s.kids||0)*4+(s.job?12:0);
function yearStepAlloc(s,A){
  s.year++;s.tired=0;s.plan=null;s.alloc=A;const L=[];
  for(const k of ["neta","kake","hana"])grow(s,k,.6);
  const b0={neta:s.neta,kake:s.kake,hana:s.hana,fame:s.fame,money:s.money,kon:s.kon};
  allocGrow(s,A);s.money+=allocMoney(s,A);
  s.kon+=(2*A.stage+5*A.work)/12;
  s.fame+=(4+Math.round(R()*4))*A.sns/12;
  const g=Object.keys(b0).map(k=>[k,Math.round(s[k]-b0[k])]).filter(x=>x[1]);
  L.push(["今年の12か月："+Object.keys(ACT).filter(k=>A[k]).map(k=>ACT[k]+A[k]+"か月").join("・")+"。"+g.map(x=>({...SKL,fame:"知名度",money:"お金",kon:"やる気"})[x[0]]+(x[1]>0?" +":" ")+x[1]+(x[0]==="money"?"万":"")).join("、"),"why"]);
  for(const pool of [GEV,LEV]){const e=evPick(pool,s);e.f(s);L.push([e.t,""])}
  const ch=CH.map((c,i)=>[i,c.w(s)]).filter(x=>x[1]>0);
  if(ch.length&&(s.year===14||R()<.55)){s.pend=wpick(ch)[0];L.push([CH[s.pend].t,"ask"]);return L}
  return finish(s,L);
}
/* what an allocation will roughly do, for the planner */
function preview(s,A){
  const t={...s};for(const k of ["neta","kake","hana"])grow(t,k,.6);allocGrow(t,A);
  const money=allocMoney(s,A);t.year=s.year+1;
  return {neta:t.neta-s.neta,kake:t.kake-s.kake,hana:t.hana-s.hana,money,end:s.money+money,next:t};
}
function randAlloc(s){const a={neta:0,stage:0,work:0,sns:0};for(let i=0;i<12;i++)a[s.money<-20&&i<5?"work":pick(["neta","neta","stage","stage","work","sns"])]++;return a}
function yearStep(s,plan){
  s.year++;s.tired=0;s.plan=plan;const L=[];
  const base=.6;for(const k of ["neta","kake","hana"])grow(s,k,base);
  const b0={neta:s.neta,kake:s.kake,hana:s.hana,fame:s.fame};
  if(plan==="neta"){grow(s,"neta",4);s.money-=8}
  else if(plan==="stage"){grow(s,"kake",4);grow(s,"hana",1);s.money-=6;s.kon+=2}
  else if(plan==="work"){grow(s,"neta",-1);s.money+=24;s.kon+=5}
  else {grow(s,"hana",3);s.fame+=4+Math.round(R()*4);s.money-=4}
  s.money-=8+(s.kids||0)*4;if(s.job)s.money+=12;
  const pl=PLAN.find(p=>p[0]===plan);if(pl){const g=Object.keys(b0).map(k=>[k,Math.round(s[k]-b0[k])]).filter(x=>x[1]);L.push([{neta:"ネタを書きまくった",stage:"劇場に出まくった",work:"バイトを増やした",sns:"SNS・動画に力を入れた"}[plan]+"1年。"+(g.length?g.map(x=>({...SKL,fame:"知名度"})[x[0]]+(x[1]>0?" +":" ")+x[1]).join("、"):""),"why"])}
  for(const pool of [GEV,LEV]){const e=evPick(pool,s);e.f(s);L.push([e.t,""])}
  const ch=CH.map((c,i)=>[i,c.w(s)]).filter(x=>x[1]>0);
  if(ch.length&&(s.year===14||R()<.55)){s.pend=wpick(ch)[0];L.push([CH[s.pend].t,"ask"]);return L}
  return finish(s,L);
}
function choose(s,k){
  const c=CH[s.pend];s.pend=null;const L=[["→ "+c.o[k][0]+"。"+c.o[k][1](s),"big"]];
  return finish(s,L);
}
function finish(s,L){
  if(s.split)return end(s,L,"コンビを解散した。","split");
  if(s.money<-40){s.kon-=8;L.push(["借金が膨らんでいる。",""])}
  const c=contest(s);s.res.push(c.lv);s.best=Math.max(s.best,c.lv);
  const txt=c.lv===7?"漫才グランプリで優勝！":c.lv===6?"決勝の最終決戦まで進んだ。":c.lv===5?(c.tag.length?"敗者復活戦を勝ち上がり、":"")+"決勝の舞台に立った。":c.lv===0?"大会は1回戦で敗退した。":"大会は"+ST[c.lv]+"で敗退した。";
  L.push([txt,c.lv>=5?"gold":c.lv>=3?"big":""]);
  if(c.lv<7){const f=c.form>=6?"本番は実力以上の出来だった。":c.form<=-6?"本番で緊張し、実力を出し切れなかった。":"";const nx=Math.min(c.lv,6),gap=Math.round(TH[nx]-c.base);
    L.push([f+(gap<=0?"実力は次の回戦に届いていた。あとは当日の出来だけ。":"次の回戦まで、実力があと"+gap+"点。いちばん足りないのは"+SKL[weakest(s)]+"。"),"why"]);}
  if(c.lv>=5){s.fame+=c.lv*6;s.money+=20+c.lv*8;s.kon+=25;if(c.lv<7)L.push([pick(["翌週からテレビの仕事が10本入った。","地元の新聞に載った。","バイトを辞めた。"]),""])}
  else if(c.lv>=3){s.kon+=8;s.fame+=c.lv}
  else if(c.lv>=2){s.kon-=2}
  else s.kon-=4.2+Math.max(0,s.year-4)*.22;
  s.kon-=2;
  s.kon=clamp(s.kon,0,100);s.fame=clamp(s.fame,0,100);
  if(c.lv===7)return end(s,L,"結成"+s.year+"年目で頂点に立った。翌朝から、電話が鳴りやまない。","win");
  if(s.kon<=0||(s.kon<15&&R()<.3))return end(s,L,"話し合って、コンビを解散した。","split");
  if(s.year<15&&c.lv<5&&R()<QUIT[c.lv]*(1-s.kon/250))return end(s,L,pick(QUITT),"split");
  if(s.year>=15)return end(s,L,"ラストイヤーが終わった。大会には出られなくなっても、漫才は続く。",s.best>=5?"final":"last");
  return L;
}
function track(name,params){try{gtag("event",name,params)}catch(e){}}
function end(s,L,t,k){track("game_complete",{game:"manzai",result:k,best:s.best,years:s.year});s.over=t;s.after=pick(AFTER[k==="last"&&s.best>=5?"final":k]);L.push([t,"big"]);return L}

/* ---------- ui ---------- */
let S=null,rerolls=3,auto=null;
const GAME_HOME="https://ishiworks.net/manzai-gacha/";
const stars=n=>'<span class="star">'+"★".repeat(n)+"<i>"+"★".repeat(5-n)+"</i></span>";
const bestText=s=>s.best<0?"出場なし":s.best===7?"優勝":s.best>=5?ST[s.best]+"進出":ST[s.best]+(s.best===0?"敗退":"進出");
const shareUrl=m=>GAME_HOME+"?utm_source=share&utm_medium="+m+"&utm_campaign=result";
const shareMsg=(s,m)=>`漫才ガチャ：コンビ「${s.name}」は結成${s.year}年、最高成績は${bestText(s)}。 ${shareUrl(m)}`;
if($("funnel"))$("funnel").innerHTML=FUN.map((f,i)=>`<div><span>${f[0]}</span><b class="${i>=4?"g":""}" style="width:${Math.max(1.2,Math.sqrt(f[1]/FUN[0][1])*100)}%"></b><span>${i===0||i>=4?"":"約"}${f[1].toLocaleString()}組</span></div>`).join("")+'<p class="small" style="margin:2px 0 0">棒の長さは平方根で表示。</p>';
function load(){try{return JSON.parse(localStorage.getItem("manzaiGacha.past")||"[]")}catch(e){return[]}}
function save(s){try{const p=load();p.unshift({n:s.name,y:s.year,b:bestText(s),d:new Date().toLocaleDateString("ja-JP")});localStorage.setItem("manzaiGacha.past",JSON.stringify(p.slice(0,20)))}catch(e){}}
function showPast(){const el=$("past");if(!el)return;const p=load();el.innerHTML=p.length?p.map(x=>`<li>${esc(x.n)}　結成${esc(x.y)}年・最高成績 ${esc(x.b)}<span class="small">　${esc(x.d)}</span></li>`).join(""):'<li class="small" style="list-style:none;margin-left:-1.2em">まだありません。最初のガチャを回してみよう。</li>'}
function view(id){for(const v of document.querySelectorAll(".view"))v.classList.toggle("on",v.id===id);window.scrollTo(0,0)}
function showGacha(){
  S=roll();const n=$("gName");n.classList.remove("reveal");void n.offsetWidth;n.classList.add("reveal");
  n.innerHTML=esc(S.name)+"<small>結成時 "+S.age+"歳</small>";
  $("gCards").innerHTML=[["入口",S.gate],["出身",S.home],["相方との出会い",S.meet],["ネタ力",stars(S.stars.neta)],["掛け合い",stars(S.stars.kake)],["華",stars(S.stars.hana)],["実家の太さ",S.money>25?"太い":S.money>5?"ふつう":"細い"]].map(c=>`<div><span>${c[0]}</span><b>${c[1].startsWith("<")?c[1]:esc(c[1])}</b></div>`).join("");
  const gc=$("gCards");gc.classList.remove("deal");void gc.offsetWidth;gc.classList.add("deal");[...gc.children].forEach((d,i)=>d.style.animationDelay=(180+i*70)+"ms");
  $("bReroll").textContent="引き直す（あと"+rerolls+"回）";$("bReroll").disabled=rerolls<=0;
  view("vGacha");
}
$("bPull").onclick=()=>{rerolls=3;showGacha()};
$("bReroll").onclick=()=>{if(rerolls>0){rerolls--;showGacha()}};
$("end").addEventListener("click",e=>{
  const a=e.target.closest(".share a");
  if(a)track("share",{game:"manzai",method:a.href.includes("line")?"line":"x"});
  const b=e.target.closest("button[data-share]");
  if(!b||!S||!S.over)return;
  const kind=b.dataset.share;
  if(kind==="copy")copyShare(b);
  else if(kind==="save")saveShare(b);
  else if(kind==="image")nativeShare(b);
});
$("bStart").onclick=()=>{track("game_start",{game:"manzai"});S.log=[[0,S.meet+"とコンビを組み、"+S.gate+"から芸人人生が始まった。",""]];view("vGame");begin()};
let busy=false,A={neta:4,stage:5,work:3,sns:0},style="usual";
const RM=matchMedia("(prefers-reduced-motion:reduce)").matches;
const wait=ms=>new Promise(r=>setTimeout(r,auto||RM?Math.min(ms,auto?30:120):ms));
const resText=lv=>lv===7?"優勝":lv>=5?ST[lv]:ST[lv]+"敗退";
const KEYS=["neta","stage","work","sns"],KN={neta:"ネタを書く",stage:"劇場に出る",work:"バイト",sns:"SNS・動画"};
const NOTE={neta:"ネタ力↑ お金↓",stage:"掛け合い↑ やる気↑",work:"お金↑ ネタ力↓",sns:"華↑ 知名度↑"};
const TKL=["2回戦","3回戦","準々決勝","準決勝","決勝","最終決戦","優勝"];
const LO=35,HI=98,X=v=>clamp((v-LO)/(HI-LO)*100,0,100);
const TK={good:["ええやん！","やるやん、俺ら！","それは素直にうれしいわ。","ほな来年もいけるやろ！"],bad:["なんでやねん！","笑われへんわ！","どないすんねん、それ。","もうええわ！"],money:["生活どないすんねん！","財布の中、レシートしかないやん！","今月もパンの耳か！"],plain:["ほんで？","知らんがな！","それ、ネタにできるやん。"]};
const BAD=/なかった|閉店|滞納|炎上|飛ばし|辞めて|フラれ|入院|落とし|3人|ボロボロ|静まり|いつまで|動かない|伝わらな|合わなかった|口をきいて|足りな|膨らんで/;
const GOOD=/バズ|上がった|優勝|好評|受かった|届いた|しっくり|生まれた|増えた|教わった|できた|当たり|呼ばれ|進んだ|好き|盛り上がり|任され|テレビの仕事|新聞に載った/;
const tk=t=>/家賃|借金|閉店|バイト|財布|夜勤/.test(t)?pick(TK.money):BAD.test(t)?pick(TK.bad):GOOD.test(t)?pick(TK.good):pick(TK.plain);
const boke=t=>t.replace(/^→ /,"");
const RESULT_RE=/^(大会は|漫才グランプリで優勝|決勝の|敗者復活|結成\d+年目で頂点|ラストイヤーが終わった|話し合って|相方から|相方が就職|別々の道|コンビを解散|次の回戦|本番|実力は次)/;
function bubble(cls,who,txt){$("tb").insertAdjacentHTML("beforeend",`<div class="bub ${cls}"><span class="who">${who}</span>${esc(txt)}</div>`)}
function act(id,c){if(RM)return;const e=$(id);e.classList.remove("talk","hit","jump");void e.offsetWidth;e.classList.add(c)}
function confetti(n){if(matchMedia("(prefers-reduced-motion:reduce)").matches)return;const C=["#f0b400","#d42a1c","#ffd34d","#fff","#de5a42"];for(let i=0;i<n;i++){const c=document.createElement("i");c.className="conf";c.style.left=R()*100+"vw";c.style.background=C[i%C.length];c.style.setProperty("--dx",(R()*160-80)+"px");c.style.setProperty("--r",(R()*720-360)+"deg");c.style.animationDuration=(1.3+R()*1.2)+"s";c.style.animationDelay=R()*.4+"s";document.body.appendChild(c);c.addEventListener("animationend",()=>c.remove())}}
function handHTML(s){return Array.from({length:15},(_,i)=>{const v=s.res[i];const now=!s.over&&i===s.res.length;return `<i class="${v==null?(s.over?"dead":""):v>=5?"g":"r"+Math.min(v,4)}${now?" now":""}" title="${i+1}年目${v==null?"":"："+resText(v)}">${v==null?(i+1):STS[v]}</i>`}).join("")}
function resetStage(){$("tb").innerHTML="";$("bdx").innerHTML="";const c=$("cup");c.classList.remove("on");c.innerHTML=STS.map(t=>`<i>${t}</i>`).join("");$("spot").style.opacity=1}
function breakdown(c){
  const P=c.p,ps=[["ネタ力",P.neta,"var(--c-neta)"],["掛け合い",P.kake,"var(--c-stage)"],["華",P.hana,"var(--c-sns)"],["年数",P.year,"var(--c-work)"],["知名度",P.fame,"var(--mute)"]];
  let x=0;const segs=[];const tot=ps.reduce((t,p)=>t+p[1],0)-(c.tired?3:0);
  for(const [n,v,col] of ps){segs.push(`<span class="seg" style="left:${x/HI*100}%;width:${v/HI*100}%;background:${col}"></span>`);x+=v}
  const f=c.form,fx=tot/HI*100;
  segs.push(`<span class="seg" style="left:${Math.min(fx,fx+f/HI*100)}%;width:${Math.abs(f)/HI*100}%;background:${f>=0?"repeating-linear-gradient(45deg,#7fdc8f 0 4px,#4a8a55 4px 8px)":"repeating-linear-gradient(45deg,#ff6a55 0 4px,#8a3a30 4px 8px)"}"></span>`);
  const nx=Math.min(c.lv,6),line=TH[nx],gap=Math.round(line-(tot+f));
  return `<div class="bd"><b>なぜ${resText(c.lv)}？</b>　実力 ${tot.toFixed(0)} ＋ 本番の出来 ${f>=0?"+":"−"}${Math.abs(f).toFixed(0)}（${STYLE[c.style].n}） ＝ ${(tot+f).toFixed(0)}
  <div class="bar">${segs.join("")}<span class="ln" style="left:${line/HI*100}%"><span>${TKL[nx]}の線 ${line.toFixed(0)}</span></span></div>
  <div class="lg">${ps.map(p=>`<span><i class="sw" style="background:${p[2]}"></i>${p[0]} <b>${p[1].toFixed(0)}</b></span>`).join("")}${c.tired?"<span>疲れ <b>−3</b></span>":""}</div>
  <p style="margin:8px 0 0">${c.lv===7?"頂点に立った。":gap>0?`${TKL[nx]}まで、あと<b>${gap}</b>。いちばん伸ばしやすいのは<b>${SKL[weakest(S)]}</b>。`:"線は越えていたが、その先の審査でわずかに届かなかった。"}${S.flopped?" 勝負ネタが大スベリして、やる気が大きく下がった。":""}</p></div>`;
}
function begin(){
  A={neta:4,stage:5,work:3,sns:0};style="usual";busy=false;
  resetStage();draw();
  bubble("bo","ボケ",`${S.meet}の俺らで、コンビ組んでん。`);bubble("tk","ツッコミ","15年で、てっぺん取るで！");
  ask();
}
async function step(p){
  if(busy||!S||S.over)return;busy=true;$("plan").innerHTML="";$("plan").style.display="none";
  const isChoice=typeof p==="number",n=S.res.length;
  if(!isChoice){S.style=style;track("year_plan",{game:"manzai",year:S.year+1,neta:p.neta,stage:p.stage,work:p.work,sns:p.sns,style,auto:!!auto});resetStage()}
  else track("year_choice",{game:"manzai",year:S.year,choice:p});
  const L=isChoice?choose(S,p):yearStepAlloc(S,p);
  for(const l of L)S.log.push([S.year,l[0],l[1]]);
  draw();const tb=$("tb");
  for(const [t,c] of L){
    if(c==="ask"||c==="gold"||RESULT_RE.test(t))continue;
    if(c==="why"){tb.insertAdjacentHTML("beforeend",`<p class="why">${esc(t)}</p>`);continue}
    act("pl","talk");bubble("bo","ボケ",boke(t));await wait(650);act("pr","talk");act("pl","hit");bubble("tk","ツッコミ",tk(t));await wait(550);
  }
  if(S.res.length>n){
    const c=S.lastC,lv=c.lv;await wait(200);
    bubble("bo","ボケ",`12月。今年は${STYLE[c.style].n}で行くで。`);await wait(500);
    const cup=$("cup");cup.classList.add("on");const cells=[...cup.children];
    for(let i=0;i<=lv;i++){cells[i].className=(i===lv&&lv!==7?"x":i>=5?"g":"p")+" hit";await wait(i<3?240:i<5?450:750)}
    tb.insertAdjacentHTML("beforeend",`<div class="mc ${lv>=5?"g":lv>=3?"":"dim"}">${resText(lv)}</div>`);
    if(lv>=5){confetti(lv===7?70:lv===6?28:18);act("pl","jump");act("pr","jump")}
    await wait(400);
    const line=lv===7?["優勝してもうたで……。","泣くなって！俺も泣いてるけど！"]:lv>=5?["決勝の舞台、まぶしかったな。","来年は真ん中に立つで。"]:lv>=3?["あと少しやったな。","来年こそやで。"]:["今年もあかんかったな。","ほんまにな……。"];
    bubble("bo","ボケ",line[0]);await wait(450);bubble("tk","ツッコミ",line[1]);
    if(!auto)$("bdx").innerHTML=breakdown(c);
    $("hand").innerHTML=handHTML(S);const nw=$("hand").children[S.res.length-1];nw&&nw.classList.add("new");
  }
  if(S.over&&S.over.includes("解散")){tb.insertAdjacentHTML("beforeend",`<div class="mc dim">解散</div>`);$("spot").style.opacity=0}
  busy=false;draw();
  if(S.over){save(S);stopAuto();$("end").scrollIntoView({behavior:RM?"auto":"smooth",block:"nearest"});return}
  if(auto){await wait(auto?150:0);autoNext();return}
  ask();
  if(!isChoice&&S.pend==null)$("bdx").scrollIntoView({behavior:RM?"auto":"smooth",block:"nearest"});
}
function ask(){
  const el=$("plan");el.style.display="";draw();
  if(S.pend!=null){const c=CH[S.pend];el.classList.add("ask");el.innerHTML=`<h2>${S.year}年目の分かれ道：${esc(c.t)}</h2><div class="plan">${c.o.map((o,i)=>`<button data-c="${i}"><b>${esc(o[0])}</b></button>`).join("")}</div>`;return}
  el.classList.remove("ask");
  const used=KEYS.reduce((t,k)=>t+A[k],0),pv=preview(S,A),cur=skill(S),nb=skill(pv.next),st=STYLE[style];
  const lo=nb+st.mu-st.sd,hi=nb+st.mu+st.sd;
  el.innerHTML=`<div class="planner"><h2 style="margin:0">結成${S.year+1}年目の作戦</h2>
  <div class="meter"><span class="cap">実力メーター　｜いま　▼この作戦なら　帯＝本番のブレ</span><div class="tr"></div>${TH.map((t,i)=>`<span class="tk${i===4?" k4":""}" style="left:${X(t)}%">${i<5?`<span>${STS[i+1]}</span>`:""}</span>`).join("")}<span class="band2" style="left:${X(lo)}%;width:${X(hi)-X(lo)}%"></span><span class="cur" style="left:${X(cur)}%"></span><span class="nx" style="left:${X(nb)}%"></span></div>
  <h3>12か月の使い方　<span style="color:${used===12?"var(--mute)":"var(--ver2)"};font-weight:400">残り${12-used}か月</span></h3>
  ${KEYS.map(k=>`<div class="arow" data-k="${k}"><div class="nm"><b>${KN[k]}</b><span>${NOTE[k]}</span></div><div class="dots">${Array.from({length:12},(_,i)=>`<i class="${i<A[k]?"on":""}" data-n="${i+1}"></i>`).join("")}</div><div class="pm"><button data-d="-1" aria-label="${KN[k]}を1か月減らす">−</button><output>${A[k]}</output><button data-d="1" aria-label="${KN[k]}を1か月増やす">＋</button></div></div>`).join("")}
  <h3>12月に持っていくネタ</h3>
  <div class="styles">${Object.entries(STYLE).map(([k,v])=>`<button data-s="${k}" class="${k===style?"on":""}"><b>${v.n}</b><span>${v.d}</span></button>`).join("")}</div>
  <p class="hint">この作戦なら：ネタ力 +${pv.neta.toFixed(1)}・掛け合い +${pv.kake.toFixed(1)}・華 +${pv.hana.toFixed(1)}・お金 ${pv.money>=0?"+":"−"}${Math.abs(Math.round(pv.money))}万。<b>実力は${ST[rank(pv.next)]}クラス</b>。本番は${st.n}で、${lo.toFixed(0)}〜${hi.toFixed(0)}くらいの出来。${pv.end<-40?'<br><span class="warn">年末に借金が40万を超え、やる気が大きく下がる</span>':pv.end<-20?'<br><span class="warn">お金がかなり苦しい</span>':""}</p>
  <div class="btns"><button class="go" data-ok ${used===12?"":"disabled"}>この作戦で1年を過ごす</button><button data-rand>おまかせ</button></div></div>`;
}
$("plan").onclick=e=>{
  const b=e.target.closest("button,i[data-n]");if(!b||!S||S.over||busy)return;
  if(b.dataset.c!==undefined){if(S.pend!=null)step(+b.dataset.c);return}
  const used=KEYS.reduce((t,k)=>t+A[k],0);
  if(b.dataset.ok!==undefined){if(used===12)step({...A});return}
  if(b.dataset.s){style=b.dataset.s;ask();return}
  if(b.dataset.rand!==undefined){A=randAlloc(S);style=pick(Object.keys(STYLE));ask();return}
  const row=b.closest(".arow");if(!row)return;const k=row.dataset.k;
  if(b.dataset.d){const d=+b.dataset.d;if(d>0&&used>=12){const o=KEYS.filter(x=>x!==k&&A[x]>0).sort((x,y)=>A[y]-A[x])[0];if(!o)return;A[o]--}A[k]=clamp(A[k]+d,0,12)}
  else{const n=+b.dataset.n,cur=A[k],free=12-used+cur;A[k]=Math.min(n===cur?n-1:n,free)}
  ask();
};
function stopAuto(){auto=null;$("bAuto").textContent="おまかせで最後まで"}
function autoNext(){if(!auto||!S||S.over){stopAuto();return}if(S.pend!=null){step(Math.floor(R()*2));return}A=randAlloc(S);style=pick(Object.keys(STYLE));step({...A})}
$("bAuto").onclick=()=>{if(auto){stopAuto();if(!busy&&S&&!S.over)ask();return}auto=1;$("bAuto").textContent="止める";track("auto_play",{game:"manzai",year:S?S.year:0});if(!busy)autoNext()};
function meter(l,v,txt){return `<div>${l}<span style="float:right">${txt}</span><i><b style="width:${clamp(v,0,100)}%"></b></i></div>`}
let resultBlob=null,resultUrl="",resultFile=null,shareNoteTimer=0;
function noteShare(t){const n=$("shareNote");if(!n)return;n.hidden=!t;n.textContent=t||"";clearTimeout(shareNoteTimer);if(t)shareNoteTimer=setTimeout(()=>{n.hidden=true},3200)}
function canShareFiles(file){try{return !!(file&&navigator.share&&navigator.canShare&&navigator.canShare({files:[file]}))}catch(e){return false}}
async function copyText(t){
  try{if(navigator.clipboard&&navigator.clipboard.writeText){await navigator.clipboard.writeText(t);return true}}catch(e){}
  try{const ta=document.createElement("textarea");ta.value=t;ta.setAttribute("readonly","");ta.style.cssText="position:fixed;left:-9999px;top:0";document.body.appendChild(ta);ta.select();const ok=document.execCommand("copy");ta.remove();return ok}catch(e){return false}
}
function downloadBlob(blob,name){
  try{const a=document.createElement("a");const u=URL.createObjectURL(blob);a.href=u;a.download=name;a.rel="noopener";document.body.appendChild(a);a.click();a.remove();setTimeout(()=>URL.revokeObjectURL(u),1500);return true}catch(e){return false}
}
async function copyShare(btn){
  const ok=await copyText(shareMsg(S,"copy"));
  track("share",{game:"manzai",method:"copy"});
  noteShare(ok?"共有文をコピーしました":"コピーできませんでした。下の文を長押ししてコピーしてください。");
  if(!ok){const box=$("shareFallback");if(box){box.hidden=false;box.value=shareMsg(S,"copy");box.focus();box.select()}}
  if(btn){const old=btn.textContent;btn.textContent=ok?"コピーしました":"コピーできません";setTimeout(()=>{btn.textContent=old},1600)}
}
function saveShare(btn){
  track("share",{game:"manzai",method:"save"});
  if(!resultBlob){noteShare("結果画像の準備ができてから保存できます");return}
  const ok=downloadBlob(resultBlob,"manzai-gacha-result.png");
  noteShare(ok?"画像を保存しました。保存できないときは、画像を長押ししてください。":"この画面では保存できません。画像を長押しして保存してください。");
  if(btn){const old=btn.textContent;btn.textContent=ok?"保存しました":"長押しで保存";setTimeout(()=>{btn.textContent=old},1600)}
}
async function nativeShare(btn){
  const text=shareMsg(S,"image"),url=shareUrl("image");
  try{
    if(resultFile&&canShareFiles(resultFile)){await navigator.share({files:[resultFile],text,title:"漫才ガチャ"});track("share",{game:"manzai",method:"image"});return}
    if(navigator.share){await navigator.share({text,url,title:"漫才ガチャ"});track("share",{game:"manzai",method:"image"});return}
  }catch(e){if(e&&e.name==="AbortError")return}
  noteShare("この端末では共有画面を開けません。画像の保存か、共有文のコピーを使ってください。");
  if(btn)btn.hidden=true;
  const save=$("bSaveImg"),copy=$("bCopy");if(save)save.hidden=false;if(copy)copy.hidden=false;
}
function wrapText(ctx,text,maxW){
  const chars=[...String(text||"")],lines=[];let line="";
  for(const ch of chars){const next=line+ch;if(line&&ctx.measureText(next).width>maxW){lines.push(line);line=ch}else line=next}
  if(line)lines.push(line);return lines.length?lines:[""];
}
function fitFont(ctx,text,maxW,start,min,weight,family){
  let size=start;ctx.font=`${weight} ${size}px ${family}`;
  while(size>min&&ctx.measureText(text).width>maxW){size-=2;ctx.font=`${weight} ${size}px ${family}`}
  return size;
}
async function ensureShareFonts(){
  try{
    if(document.fonts){
      await Promise.all([
        document.fonts.load('400 64px "Dela Gothic One"'),
        document.fonts.load('700 36px "Zen Kaku Gothic New"'),
        document.fonts.load('900 36px "Zen Kaku Gothic New"')
      ]);
      await document.fonts.ready;
    }
  }catch(e){}
}
function roundRect(ctx,x,y,w,h,r){
  const rr=Math.min(r,w/2,h/2);ctx.beginPath();
  if(ctx.roundRect){ctx.roundRect(x,y,w,h,rr);return}
  ctx.moveTo(x+rr,y);ctx.arcTo(x+w,y,x+w,y+h,rr);ctx.arcTo(x+w,y+h,x,y+h,rr);ctx.arcTo(x,y+h,x,y,rr);ctx.arcTo(x,y,x+w,y,rr);ctx.closePath();
}
async function makeResultBlob(s){
  await ensureShareFonts();
  const W=1080,H=1140,cv=document.createElement("canvas");cv.width=W;cv.height=H;
  const ctx=cv.getContext("2d");if(!ctx)throw new Error("canvas");
  const dela='"Dela Gothic One","Zen Kaku Gothic New",sans-serif',zen='"Zen Kaku Gothic New","Hiragino Sans",sans-serif';
  ctx.fillStyle="#fffdf8";ctx.fillRect(0,0,W,H);
  ctx.fillStyle="#d42a1c";ctx.fillRect(0,0,W,168);
  ctx.fillStyle="#fff";ctx.font=`400 54px ${dela}`;ctx.fillText("漫才ガチャ",64,108);
  ctx.font=`700 28px ${zen}`;ctx.fillStyle="#ffe2db";ctx.fillText("芸人人生の結果",720,104);
  const name=String(s.name||"");
  const mekuriX=64,mekuriY=208,mekuriW=188,mekuriH=560;
  ctx.fillStyle="#fffaf0";roundRect(ctx,mekuriX,mekuriY,mekuriW,mekuriH,10);ctx.fill();
  ctx.strokeStyle="#eadfd3";ctx.lineWidth=3;ctx.stroke();
  const chars=[...name];
  let nSize=64;ctx.font=`400 ${nSize}px ${dela}`;
  const colH=mekuriH-48;
  while(nSize>26&&chars.length*nSize*1.08>colH){nSize-=2;ctx.font=`400 ${nSize}px ${dela}`}
  const perCol=Math.max(1,Math.floor(colH/(nSize*1.08)));
  const cols=Math.ceil(chars.length/perCol)||1;
  const useCols=Math.min(cols,2);
  const shown=chars.slice(0,perCol*useCols);
  ctx.fillStyle="#1b1511";ctx.textAlign="center";ctx.textBaseline="middle";
  for(let c=0;c<useCols;c++){
    const slice=shown.slice(c*perCol,(c+1)*perCol);
    const x=mekuriX+mekuriW/2+(useCols===2?(c===0?-28:28):0);
    const total=slice.length*nSize*1.08;
    let y=mekuriY+(mekuriH-total)/2+nSize*0.54;
    for(const ch of slice){ctx.fillText(ch,x,y);y+=nSize*1.08}
  }
  ctx.textAlign="left";ctx.textBaseline="alphabetic";
  const tx=284,tw=732;
  ctx.fillStyle="#6e625a";ctx.font=`700 28px ${zen}`;
  const nameLines=wrapText(ctx,name+"の芸人人生",tw);
  ctx.fillText(nameLines[0],tx,250);
  if(nameLines[1])ctx.fillText(nameLines[1],tx,286);
  ctx.fillStyle="#1b1511";ctx.font=`900 40px ${zen}`;ctx.fillText("結成 "+s.year+" 年",tx,nameLines[1]?348:318);
  const bt=bestText(s);
  ctx.fillStyle=s.best>=5?"#9a6f00":"#a51d12";
  const bSize=fitFont(ctx,"最高成績 "+bt,tw,64,36,"400",dela);
  ctx.font=`400 ${bSize}px ${dela}`;ctx.fillText("最高成績 "+bt,tx,nameLines[1]?430:400);
  ctx.fillStyle="#1b1511";ctx.font=`700 32px ${zen}`;
  let y=nameLines[1]?500:470;for(const line of wrapText(ctx,s.over,tw).slice(0,4)){ctx.fillText(line,tx,y);y+=44}
  if(s.after){
    y+=18;ctx.fillStyle="#a51d12";ctx.font=`900 28px ${zen}`;ctx.fillText("その後",tx,y);
    y+=46;ctx.fillStyle="#1b1511";ctx.font=`700 32px ${zen}`;
    for(const line of wrapText(ctx,s.after,tw).slice(0,4)){ctx.fillText(line,tx,y);y+=44}
  }
  const handY=860;ctx.fillStyle="#6e625a";ctx.font=`700 24px ${zen}`;ctx.fillText("15年の手札",64,handY);
  const gap=10,hw=(W-128-gap*14)/15;
  for(let i=0;i<15;i++){
    const v=s.res[i],x=64+i*(hw+gap),yy=handY+18;
    ctx.fillStyle=v==null?"#f7efe4":v>=5?"#f0b400":["#f1c3b5","#f1c3b5","#e98d77","#de5a42","#c4261a"][Math.min(v,4)];
    roundRect(ctx,x,yy,hw,54,8);ctx.fill();
    ctx.fillStyle=v!=null&&v>=3&&v<5?"#fff":"#1b1511";ctx.font=`700 18px ${zen}`;ctx.textAlign="center";
    ctx.fillText(v==null?String(i+1):STS[v],x+hw/2,yy+34);ctx.textAlign="left";
  }
  ctx.fillStyle="#6e625a";ctx.font=`700 26px ${zen}`;
  ctx.fillText("出場"+s.res.length+"回・準々決勝以上"+s.res.filter(x=>x>=3).length+"回・決勝"+s.res.filter(x=>x>=5).length+"回",64,1008);
  ctx.fillStyle="#d42a1c";ctx.fillRect(0,H-88,W,88);
  ctx.fillStyle="#fff";ctx.font=`700 28px ${zen}`;ctx.fillText("ishiworks.net/manzai-gacha",64,H-36);
  const blob=await new Promise((res,rej)=>cv.toBlob(b=>b?res(b):rej(new Error("blob")),"image/png"));
  return blob;
}
async function paintResult(s){
  resultBlob=null;resultFile=null;if(resultUrl){try{URL.revokeObjectURL(resultUrl)}catch(e){}resultUrl=""}
  const img=$("resultImg"),waitEl=$("resultWait"),shareImg=$("bShareImg");
  if(shareImg)shareImg.hidden=true;
  try{
    const blob=await makeResultBlob(s);
    if(!S||S!==s||!s.over)return;
    resultBlob=blob;resultUrl=URL.createObjectURL(blob);
    try{resultFile=new File([blob],"manzai-gacha-result.png",{type:"image/png"})}catch(e){resultFile=null}
    if(img){img.src=resultUrl;img.hidden=false;img.alt=s.name+"の結果画像"}
    if(waitEl)waitEl.hidden=true;
    if(shareImg)shareImg.hidden=!canShareFiles(resultFile);
  }catch(e){
    if(waitEl){waitEl.hidden=false;waitEl.textContent="結果画像を作れませんでした。共有文のコピーは使えます。"}
  }
}
function draw(){
  const s=S;
  $("hName").textContent=s.name;
  $("hYear").innerHTML=s.over?`${s.year}<small>年で幕</small>`:`${s.pend!=null?s.year:s.year+1}<small>年目</small>`;
  $("hSub").textContent=`${s.gate}・${s.home}出身・${s.age+s.year}歳・いまの実力は${ST[rank(s)]}クラス`;
  $("meters").innerHTML=meter("ネタ力",s.neta,Math.round(s.neta))+meter("掛け合い",s.kake,Math.round(s.kake))+meter("華",s.hana,Math.round(s.hana))+meter("やる気",s.kon,Math.round(s.kon))+meter("知名度",s.fame,Math.round(s.fame))+meter("お金",(s.money+60)/1.6,(s.money>=0?"":"−")+Math.abs(Math.round(s.money))+"万");
  $("hand").innerHTML=handHTML(s);
  $("autoRow").style.display=s.over?"none":"";
  const E=$("end");E.classList.toggle("on",!!s.over);
  if(s.over){
    const key=s.name+"|"+s.year+"|"+s.best+"|"+s.over+"|"+(s.after||"");
    if(E.dataset.key!==key){
      E.dataset.key=key;
      const bt=bestText(s);
      const lineMsg=shareMsg(s,"line"),xMsg=shareMsg(s,"x");
      const lineEnc=encodeURIComponent(lineMsg),xEnc=encodeURIComponent(xMsg);
      const mobile=/iPhone|iPad|Android/i.test(navigator.userAgent);
      const lineHref=mobile?"https://line.me/R/msg/text/?"+lineEnc:"https://social-plugins.line.me/lineit/share?url="+encodeURIComponent(shareUrl("line"))+"&text="+lineEnc;
      E.innerHTML=`<p class="small" style="margin:0">${esc(s.name)}の芸人人生</p><div class="best${s.best>=5?" gd":""}">最高成績 ${esc(bt)}</div><p>${esc(s.over)}</p>${s.after?`<p><b>その後</b>　${esc(s.after)}</p>`:""}<p class="small">出場${s.res.length}回・準々決勝以上${s.res.filter(x=>x>=3).length}回・決勝${s.res.filter(x=>x>=5).length}回</p>
    <figure class="shot"><img id="resultImg" alt="${esc(s.name)}の結果画像" hidden><p class="small" id="resultWait">結果画像を用意しています</p></figure>
    <div class="share"><a href="${lineHref}" target="_blank" rel="noopener">LINEで送る</a><a href="https://x.com/intent/post?text=${xEnc}" target="_blank" rel="noopener">Xにポスト</a></div>
    <div class="share"><button type="button" id="bSaveImg" data-share="save">画像を保存</button><button type="button" id="bShareImg" data-share="image" hidden>画像を共有</button><button type="button" id="bCopy" data-share="copy">共有文をコピー</button></div>
    <p class="small" id="shareNote" hidden></p>
    <textarea id="shareFallback" class="sharefb" hidden readonly></textarea>
    <div class="btns"><button class="go" id="bAgain">もう一度ガチャを回す</button><button id="bTop">トップへ</button></div>`;
      $("bAgain").onclick=()=>{rerolls=3;E.dataset.key="";showGacha()};
      $("bTop").onclick=()=>{E.dataset.key="";showPast();view("vStart")};
      paintResult(s);
    }
  }else E.dataset.key="";
}
showPast();
window.claude?.hot?.snapshot?.(()=>({S,rerolls}));

const boot=d=>{if(d&&d.S){S=d.S;rerolls=d.rerolls??3;view("vGame");resetStage();draw();if(!S.over)ask()}};
window.claude?.hot?.ready?window.claude.hot.ready(boot):boot(window.claude?.hot?.data??{});
}
