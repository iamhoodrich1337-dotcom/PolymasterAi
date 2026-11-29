"""POLYMASTER AI: single-file deployment (build 2026-11-29-1).

This ONE file replaces app/main.py. It contains the whole current code base (40 files, compressed). On every
start it writes those files into the project folders and then starts the real application (app/main_core.py).
If the new code fails to import, a safe-mode page shows the error instead of crashing:
open the site with ?token=<ADMIN_TOKEN> to read it. Do not edit the data block by hand."""
import base64
import html
import importlib
import json
import os
import shutil
import sys
import traceback
import zlib
from pathlib import Path

BUILD = "2026-11-29-1"
os.environ["POLYMASTER_BUILD"] = BUILD
_PAYLOAD = """
c-ri}iE<oSb}05MDU3RpMHY%xSO}uJt34oz?xq@CM1a%k0TA^PRS6&mwRL3`Kn#tDS>joerSMo0cG%&t;`!M>(9<)m>DgKl{sQn9{3SlyUGrw4
0J5bS*&{_0m3Ke)+;h)4_bjg$lF{gHGRp3Dll=H#n2fu%(fLAiA?uHZ<4N?Rd^p$}9FB+mXmUQv21k(;Yz)r#RLNnIPoN83^!)LQ;dGLYtI>mD
_q-ZCN=NCSn^&Vxc6Od`zUri-Nv6Bazvv~s&T-m5SM9rL-l;~1(*gW9PkU)+Qm9%>UrlOBem>}ALp?11+)neH`j#fJx>{#AIL!3KkJ3pyPbU*t
OKw%_CX?hK$<tcSJ=oQ|2Uf*?GCsj?P`}pc4G-F#UX~6fs{TXx^pL*TZHC>nmrGMs^9lVb*22QWVJ{oD^FcDokB7R&b5*h}1;xgBb~H$Os=+q>
D%P5elWwXi?cfiq&N$0YV5)=UC>^UhFW}n~{^Zvjo~Gk*279LJ#(RSZ{<pEU)&A)5=GLR_D(vWCGVM(O1Jc7o*w5@VtrBEUvR<zm^@d5et^0vZ
Pfk<kx2}1b^fG{aTHPB|tcm35_%!R7Dd75Gf7_k&PA?7AvtT?NIjzz*pfXMrMw-GvR^ziYnH(FCq=TbukVZ)!NkN;x6kF7iPG>q!IvT+{!~O`)
M_YXl&G0Pg_0ox+TMm<(q(|rNUfMmvlf~ujK8#>D=V}>rFou8Nryg{B=f%d(=EtA6x1Vo5+-C4YA8kGz3hMmJ0J=RLbqNf6gE5`ysAbM~JQ}Bm
*{jyx0#T2>g=#cOj`G&--h!qkdkg!OJvxto1W`N7hjDk(MDkII7C*#wMgMK|bT~+xj5gzRG93@1?xY4)4~Jt|U|fl^L--N_>ZVkeJEZd;QMa;N
ardC<&;c5wn{_6;Fi;go-IsCj=)zjeag8fn03eep)^w7yB%4HLlq$8aI>aQd)UrV~$r6AmP{T>mlO7K<ID|dBSMCnGKoXLtv4H6N4C5Mf8v{`B
2%Ki=+1^6MUak6ESS_qaNNvnyt5UxHQ>e_-uz)8Mh7UOu>$4hjMfaFub*bM?vfjDw&!QCok~S5#$0;DxkJD~@H0YUu1iG&cWcC)2MC~m!;jiZ#
&o^HnQtd7DU>5vw>)FFkHy`m=58PN`_J&mLfhI%v(oVmaW|MPldb;a>+s8pVgxOrof754sL8{pOw(pEK9fVr=U#aWvI63PM&jzZJ`Ax;?tI;r@
j#E`^e!C+M0TbF#l;LHYtJ?lo9+CD)<^?!7=*IM^8ZA|vK6_a|n^0e`VW*N;ZD+24HoN}k;*?D-fwnb&J(qkk99gx^$2Oc7oc4t?FT5SFI%A-^
SrE~%OCsr}*rM~QMh`d`xh<fYbA8mdHnw-#4?lmnwHXb^M1HV^&~~iu(toc1+2+R1Cz~&H3!dyn@R%!fa}GIwY{LZs=a0bNj51&|TG4X74maw2
N52PGz^;4#6#*Cz&+w4T+3p?yOO<wDTCssEGhcCm?Wn<Vf`bc4n@p-juB2w4qDpNz?gDTQ&ST{3W_MPp)M%-3KO69(t5Ks~uPZ_W<v>YemwN01
Do$`8=yI9RewtH#2vlnlr<IEcE|UoQ1HNYfO@WN%X*WhFRQ7}0VjU7^XY}{@9c%(GAudwl3Shl`OoLM-O!nu;A6=Yj{9EG;F_l%}acf^p(;OF4
sr_gOJIh~nY1WNeEoMU%cb#>s5$q<ewY4*zral&NWf{E;b5^fL9E*fxT{`+T9C~j-%^1IZfv0$4PYp;)#<$d@hJP`UVGd2c$}fjX<v{2Sg=Ngd
4t|^h(ykEVj>f?K73<JvuH;-QdAFp$=yv3{UE%?3BCo30myoWRScl31wIXKfM14Ug3Q!}Aq%4y7SSnv#G`;t4jHN6eT?<XQ$-H<fwL1Xday(tW
0iNb%c$#~7YGGw=uoBsW=>+7ElndmCgIv<jXgoYf4zixmQyX#gSXLcCon<D$Ft0wXdS(y7YTSuE8I*bgjp3^v5TvPe1RY_ugW<3T<?2&~Ikq1m
J3Aa8GnzBVP)u^adYGTvd*>j2ekJ0gc<f<4erjX!+pz9N;#Mqoku&F-sL+5)O8kxue?LuK4qrD`sMm*Lhm*frYzT4lJd|*9QxxWbnUm?zM!^hS
u9YX!O=*92PYBj02xv>ua2O>Axta6s$$qp*T@mO{s!_cLM=JU-YNU&eC65u$6GkO#o`PdD80#>T%#axO%cLBSf97G%()6UfBPk8`q=lA}wkXcS
X-Z3mpPOY4GOMHMOr*x*QF4x$*d(+CL_zIeT&vY8b5r#ozOxDf@l^(p1Ez3G&=0U;fV#3g8vt)V=%leUtWviXTdGeoI2evLGDdk|nzuV3ezsPY
mQZOmflY1gEnNQdo1b6)%jMUXe~d1_z5L~y{~rGQ-J739-uUS&xROvqdex}}p&|h~1K)>ZT$R$bnE75I#aic94O%fk;C^qs+V=rB`2ORLRL{I7
S2ahPkk_|wt65Z|+qY?T7d}Z?z=nKtfdBxEH&v_nI5x~RlHFwlEn*s>>34)`Ai@E4fQz1Q5EtL15a#59#2lTf>Y$2>Ew8z{bt-sG?=8R|yUnF~
eV_JB#w86Gl{xS$p3xa_8>cX%5a6ibt!|!j94KzMOrsegUxcLVFiU$~BKpX?#YR6|35&&AJL)b)eSWKjT$e?x)XqS{PZd9>_$XuuwJHGQ|2*v<
pbEia1EodQttG$@YW5F!KH&N^)0cOWUNXkBZn1yaB<<(TAg2p+-`yAOBJv`N5wT9atH-1jjXTf|Uvz4SmN_stz`Bk*Y2L<<jFzu2H1aV~Ly8go
07=~@(gUy0&Ts$+f0~-FH0xS2!kvf<cdTYknfr2h)s8TTFi*h&{z3;PMpiA+(?l5OBj6RGR)pHXMrF4y*R<COeb9%la2=0~mY|#)1)dPEJyS8r
_!>6VV^D$ojXN?c`$BdPjsGkV6DY%~VWa5x<tkm!ekXcj*7#jV8_awm4^ze}8og)J8kV4jxD80CaT{nGVz=(q(~DU6Xgb}68UiUJ00|0A2PXs8
Ou|5>300q`88esB9ob{kgqSj_jTPjo=f@Qd3GdOx0ED!Wh9Y??%8CqefI3h$F^lT5Fb%y<2h_{!LDEl2sE!8}f+BvXMgxRok?1+3&Jq&w3ARR^
BH=m$3>;Y`P1UO?q4mO{tu}q)(eqK-!3nr8Q8mKy*k;c<hsZ<;jCQf{zA5AfFbz@fVT^7gY*DfCqPWvMBePNXKYmh!y4KrT40EX+OrdKK)OiR?
(NB_r{+bO=fqwX3N#TB&rmSn94y*xl9E>*Env>pCCgP~eYXi4<23#%F#x2b!f(}ak2MehHm2t|jzLZ#;AZ$%3X~yA^M)5SD_iV!IaNM^V{bK1Y
?~JpNQaVtf^-by9r@1cWp9R934idO5=^{WN%TH|2@Kyy1`ut{~&b}(OzZHkjYG4+Xcw=`>!M;{@odWlp9Q4vaWvgsIDA5^oP;JAQ!b2HMH1($g
Ra$(taWTnxy74DMkBQy3!i%PbKZFr&JS+G;CUm;1%jtzx{V?yWtmzc>UDG8q_A#oIUuwV!o(;z*_?%+4l`oZ9uRs9%VJDf`Fv_R>xFgs=RE3C%
P>C7~V{t`G%JvP}B+L&Bw5Hx&BAXZC3-w%H!eb__bYFc(LI?`7FbGStKDoS(TvuOlq*xGJzq$O)<yV(qzxnB#pI!d(^2;~Bi15!hKY>4g2F1U+
{N~LsH2*jE<#l}?VMvw~K>YkY1x$6eRW1jDN%R*jo3xjS(e_5^JpuyiU}5Vj6r>qS<-A3|s*z1>P#Sl8(Iu?s-~YE1$r)by_Ny{<%B66Y(yw4G
<v`s15l9JWM^th!q}V<g-h<_TjPrn#MzuZcwSJte&;zA59U%hx@Ayi_QYu%ng;Y8=bHAYtg0B%m{r_EGS4ySu&;rXJUk0<DTO9qhxk~Yw`3A3o
@8Zet-8|d5?{yZg?t71v`o0e?*%R9TBpznm7a0pt_l+)lp{h+?j{$CzW5>>QsBA&;>OdX3Hb#}-)d>IlV=+FPY4%!b*g8pHO|Ea5+8K`18X7>g
kEY4Et7_91G?r=uZ<_YzFlDvr?-p=Zz4<LDgVuk_){nty4E?<OL=`)i2Y-w;(HAn_J!lV4V33ah1JjT_9`|sTO^%Dpf!>lFZyJ{^E)Xi*2AJ6P
=GNxJov2~-x$1vv7D#iHZlBa(`d+by7$temzrH85Y!Np=RtUWS>ky%RQIvNQU~CYeaA%)Ie2j7+JDqee>77UMU<f#Ml17u^Njiv7x0L3Uns7VR
u2pKABpksJ)?pJ#w#=I(1&G3Z%B^{W@KD*(H}?@M#IFs8XR*Tl+H}%^J=3S6h6rQ~HL2TO?s6Z9EAv%(3V7btuaEA$h#=V05wPH{M9H8_)A=B}
SFaa%87*akXmql-Kt`gpbD~A>rbkHRx@;_{P6algYD89ty>lUFXpKo_Jhg&sWlY4{FeSAp>lqFx9=%M$e6yUG72F3`m^zqdJ)(m{ppk>qY&;yu
vY$WO`uqv(=H`p`gO`uD#KLi$j)njUWdhk&#*yCPkG%&YDpr^xf_25vKqfm(|Co|Z2b~FQgg*Yg@f7%5AYMWuM(5pRFv&WqoOJnZ;kbumua=&Q
s{R1rzAfLXk^1W)P2*A4A)?p;0Oz_awwoyIB<poybpdsX{loy%_F>jbfxkoeA`sOlfCF%WP#?;slf%XPRQL*@1RvnW7$W1Z80*oft-09<b^K;~
qK(IU3#J-$Z)(Aj?M^#<U5aQlJZksS)3j$QJ%0MpGgS;&G{#q*^xTwpj+4Prx`@gcbBGah+tabt4ZistjZ?T~?hsKN9X0RXRUez`kME-x-8+U~
&DE9VrMryqIo?vz`vjOZI4Aw~!En+h%45bT)ES-)fWgYTinW(RX&s}Zq~A~6nI2CjqZ}qjMT>A_)=Yi4-TG=2?=XftA*1Ol+tVQqw#SnB=5Us`
<u9kBvmCoQ%NO(Mf!2EEi-CDTrMvt~V?*FvGEd}EXloY02A-l&>!3(rwy>nR>M+J#Sq*Qs(eW6tu2|K3j+WOBwlb_~GL0NXYRXo1ky<~?)~3eN
s;a>kHM4$RHw|5BI+zTna8>|@fogiRf?#e<$*zND#qALwH!;RmPj)2%kWv(sbmeLjLJP!Nz}Ah^9&xb6s%HM4<+G`>tZInGNTAA^J)Sbj4gx6~
w0qeX)2y3K&Yk^q;Fynq<?fpDdaYq~&;{1$xIN9g_NMFha9hJh(YchXQ`@F4DJqg6{PSKm8sQClFv>&d!?g}muYwr}xU4qx3<zO(kHT2WwW_q{
vSK)rE-tQwFs83EAez9l;Y;8l{5|SS>^Uvft$KQg{8}qg>m=>LMjnn6x<c$4t1_4AWY}f^$SKm)!|<x=IT~hknxQ=GkS{fJRjZV447=U@iaw}H
umdjtzQ-oSh6}?E^>zDwy8HX-<apQ>tOpU{FniUutH+%l`eo5T%6G_OTY>dD#ixexBuDWeHa8@YYnQ{d_{frb6u8Md(dlk49TfZ7pJ&W3dhcpf
-P3--E9q1N8ukg0VsdVvXK{$b&Pm$EN4`S>8zM~6!wLCStP<oMNvgAWLL9(lIk98KkGZz(nxm^&{O35m3%Go2v!Jdp{Rt2n)VPK`Mz1G1!?~W0
fvg$lJ2DTOu%#TnxhLa-L)jP~h{nL_<Kd6>;X59VvmYmXIF08TU_DPa7R$yKepPQGui6C)a#b^ersWeyXKLa3csNNrATXjp2~v11+95d+gpC{>
P(k*+^*4(fIN0J25B32K`r$3q+uYi4=l>vub&qwG8V{n#)d)r+J19@Gu-4*O-KiGWP{*#;mo0Vd#-k^XpSE|NeY*KniBG)8=o%6Y2efLs<;R+C
<kQipm(esGC@WhJXNI~m36(Z1ieGBI;Td_aIcNKTA?BWHYYt8qyKBvT)KF%lxDuWRzIF^t@G(}ksv5G_vR|w>EYLn45Cz5oK~~SvM3Fae!8?*h
$;1bfQDPe!^wMb5OFAj+Lc$K(<Ln@1RK!+`LNMqxJFP`8(xexWHWt=<K%)YjyTddWY{_!c<xh@buW`y`z56~KL6Ak!8;E)pMiA#ch58`K^tc5p
!f4yNU1%|;=Onzp`E4|cNl;-7Ld^s{Oe0SVaG#_(c_L3bwTi}i<)G>d*5w?#cLiz6{_-iiC`PfK{eWG#duboeDeNTcDneZ=)rInM)cd0@!n^(K
2({jh@=_e(l@tyadoMfCPUGYuT+k;DkB%&Femv#)36+<71O7`6KmUl^BoMdTwlnW^L<*MJr&l}_Ecd`@3;?nFuwlgt9w}#GUR`YC;Sd=hTm#I2
#Q1il2Djp{cM9Xy@T?3b`R<Zjj%+!?eZ**jNgdp!2W1`&gcqamLj!`GEIoj94EY@GEwEJArUz&e<=L9k@5<_i*H%;TfNoJ^a}3m-&X{|*qyyyj
+c~O+lQ>N4A9qs##{|iGo*brddks)jLc9l3k;=*I413f5K>ZDeXppAeTuxVdig&{yoRVlmwql%~W^@n_fiR?9hvd6z)|m=yr_wBivvP=c7$)(O
?1BUdbgf1&dw=07H1-yPY*SDREZrTX@DD410iOmz6)+a~O5lwxRO#$&JlNVaj(yR_qes!hXIn3yJdGZI6g_>m6K(#@<L#Yo{pK0{VB^KZPc~k}
_f{%Y{`BS6R`h7|qm7qaJJGFPdX#j|Zy5}kp+DyHRZBG?N6Q!sLu9i8h%}xK+Ds0}8!?PY8+4E48V5{+C_(EfxZkFuTC_pKAmIh_N>l1a2h#~)
)G5;N35H2PG=uGqV*Eo}yUQ$3(iE!5BYVX`Erz~__Ce)7RTOGg15syki~?t@2u-B`wQO)W1b{sf1awvhYnhJVrXyvwWu<?eohWuJ+ws1#d_@ot
A_jnBU$B~hPtHdefI>6A#Z&fl+E2$oUtqJp2NMNp5VpIM_2Ei|jTobX8K1lQu+`^qtBvX11~0?>7#GdvIZZ&xCz~%GKa3mqtI_=m-nP&Agl+%z
Rt>vOa_P23swde(T*vcs;AHS2txEweSPs>`1^`-EFo<h_PVTn9kKKxQ5l)3P<9Ou`qx)(NQ2Q7t(;4&u^sP!0hZ&(MNPd^upDb4!nBwYTvQM5p
-Tb`${Ke+O$J>veJw-|WzWTcTa03o+E5Z*55_|w*2*zHsYGk#j`s+7)Mb`mclV+Q6yMbg_7c1eZeC|83QD)u1o}8mY<9r0)fvI<E;Y~LJSeSRY
Pj;Scy^xR2t#0*skaSLv$pIEnMd7H*b5vEmIsx7&N9-zj2T+t1QP9g1aMdy<_W1|ob=7!|urxQLK?6=lZK)7?zeGi2yQ|?SKSMQzE7CJ^C}SwR
3Lenzv}eM(5G8Eu&sCy%<~PFHnJ-eXIryaS2eHJ^@LqNZyO|7Pm|asLfnxPtBDak*L{NHf5sopCz$kV;`WJ;`J>;%i6`rH!#;s?ALsfHU=uC`S
jO>dGu8x*kVodg=t-`}fHA2UHm?ji8YN*s(sA?d!)E^b;4+ie^rogQ8i*qaw`(uedWx~_I>7aR_LTjQ#+g)XW<RCCc13>aBeUinrb&mA;(TAjX
ko2jkT4yo$9<u_|mw(IVk0KpTIECvm&0A(I8rPspd349xig>h1z1Ffxhw~PnL6@&$Po9|o1B%*d#eMI|Ehd1ttIG4c)Vy{)>GyoMB~=FvRl05B
xY*ECeWx1*ITsOo3a@OMAnRA1yC8d=D3v0L>XxMXj08@s5Sa>5JVLgHo;VTxt00acH;s1|io}YB2qB;c_r1Y${Tw2T0j>z2@p8NmUt2~ydkgj2
%6)#VRmMJmx=Vn#7w<>IUYEpBx<}!L1H9X%ried3PWQ>VCx;Oq41u2Fji)SQBD8b@z6?ZOHkJgT6i!|am;7+r>qgTYh4B>rdz|)0aAqQOdjvQ~
!$Y`$#w6w=DCkD-=P3wGxn|20KcDqeWA~B}o|wBvf0`8l4$#i3$B(!VVAzMpY3D>aET6E*tdIlEd5YTP12`t_gG@gkXf2sBXP_!ceo|7UR2j+-
7e)nYw{}&?qykklL0*^!K;t4^0OPBIuy)tX*ZSzTUvvjDGW7rrDbT2kUyXq_C1(^Zt4dlIIQ?4bZ^9tJwbV;@X;I3FX5SG4pyF<9;a#N~)oQhU
f@gG?jp4sBOaqw4<Lu}dKT>5bLPqHX{m_PIy1KGTc{E1BKu!j+!Q2oC7%`7=ooyrs!@(kpSEnh>pc*|*o&xDOMA%LTh_I*t5$4emAE2*h`8qvM
6PgNn!zE|f_3r*mmpIsQ%U_rp7rlkGrH=t1jLN2N)MQuFgZ)a?D{yUrwObv~yK9Y5_j_*a7rpf2Pt$X9(yK;~ktoaGJ0Nk$pT>``a<wBL>nmfp
grg5+Uq8V2(27!B#x&6n*&zzg2+dnf935f~i%%fMfnbA`Q;LJ66}|s8bQ+FN((_g?=^u2HsCNn|aY`P463VA#j)!{*L32xGg%l5VyFb!aNrZ7G
AYFhoxM)L$?z}>3>dKYzmB20#33XYbKL)?J(jA#o_<}}*@5V`P7STb{+D6(Q<9~!a+-CE1%Qh)UCGjktg-Z(fsQ4l#4c0?r)$sg88muA$qJIJK
asGiA=%cVI%3->z)mtp7jZyS#M!+CU&Z+aN{Ec%!7bm*d+br}}qt1AUI$Z)rRo<BSZ&ee239)(#>{65DTN+lQ0>JG&>ZdTNTV$ul1~|8%zae)y
Na0cgl0O{u&Z88$!wy`~B*uCm$67}~;|2}|D@G>ZITpeaFeYf|#Uz(<q&u@3!(}CB0v7xWfyMT8C(2teL;JJ}lfkN8f^~I?T&++UnuqQm8H9FM
cvl`PSeZ9XNz}4@8(m1^M|cqKTxa#X>#RN3OBUAAV2m9Q!p2}dE}`?=j7z;a;|i!<Mh15Sz5|uoWiNlzuE^5h`w>juR5pt<m9Y<tH_<kRxH6kJ
DHdRh4_k(TnrHd;;X(#ibyU^e7(fTkftrL*I|DS>LQP%hn&mP@^p_R`E#uR5R<yY!`&9f-jJ_pIP<;v+<lh3IFqCB`APOC**axMp0s@W|RM^r#
1(<L78!g*j-RNmtYdST{kNVD+1MTogm)CdlbTos{CFl^B*)C^!=|3S>cc$RB>q~B{1;GvFHs+3N_>Kg;#RS!tyN=k#732|`;+fE_7lW+yEG9b0
=Gtrf|JmE`kiAvxt5?_JN1a{29zPmH;}X`C#by(WxM@V!cAHdsZ6myTG?fKOv5_hoYy^yIy|yZVd5bAYjr=MkCbH_c<&46<FfjYp5_`}qu0Uy&
IH+;ij8)hiGj=Vp!XUd{QM5FyTP3x+_PiY@7#qd)7o@@9kC|rzwPGfEfISI{0Fj`QoV#!FKb2zp8W~`;;Y7CC>>{oNZxX7Du~p(CHZ!ovh6526
$rF@#lNJ5ySu!4=&UtU);nuSU#MKZLp{J;3^j;4CkCcpO58e3FA$yS!agPtB&#5VBMz5g@^n>OnUieYm7eq60w?jdMcZkeN$UI!x=mi}*l~KF5
4WhbKw=9NrmHx=5PX4~A6hu^u#$mT%5;p?|wuy|EN|g5035SE-?<&q3iF5HHqr?CX1MaZSRxiw~UfGNAv@TC=hf0U4;r$`v7229AJ?$A4+=G{&
<8CYQcdl)cE1`6sY=21n_o6s+CivD;b)OW!FTALJ)*THg)I|x(&A$ZI)tuN?HtT-Yy<*O^uJ&<;&$s6?ac!++HbvPYn~iClVb6yEz8+a->uA1L
#Xy~7@A5^NkSt%hDm0y`u^hzn!ZP(YNA%)(QN$zp+dH1~9ZiGC0#a*cyZgm0*xe7q`Ec6n1%d5he-Y3i7=$2w@4E%GeOCS?fgBJ|*um#NtbD?(
*vGiY?~)hOZc_hYnK4(n`2PXcjBo}Gv)?s;W;(tulZJFloR)Igw}j%ec-mZ!8{~STc|klVg8cCCFi-U-{DAzDp`xc~keDv59FK9ei7ULTj_0AM
yuBF748sRZB>M+iVe+qvve2&Ts7I;-|8gqOLUi0Ain2rtAxB*Li@xDn=+l^750LYc1?a)G9H+X!n1#<XI1lCItPr}0gduG3`u`pRw1*}J7*@5P
k}iUMbH)COVkn??;#_$RL^0xZw6e5Rc^}Wh_?+JDfPPSGSX<2<gy#peYZPl3RryTMsAz#MSovn4vF@<oy@yyO#sp<70(UQmK}WJE6IhCG#3d6y
G&8^ZT6gQl(!6T+bZgrx-@xsQ-faU6US%1k^?DpABR4kG(}9UYF;7H`vMc;1kt)isU$^3Pk{O3{d;kWj%}={%@=PH~+Z3m?B>9?W2%-(m_3PN%
CT+9Y*i4UVWbp{s(R^k(I@eD8cSp-BOQc$^P(Yv3&=_5$$t8gqka+QHWo?|2CkGt0AF}fEPQBi&*9*4F!H}=TIZ$S<+T_P*0v0ff;7LvNs9dq-
#FOw6e?=ce<*_F$K$4^^GOoDTJCC@ITG%oTVjU{R;y6g7`4qyWYK1}!_Ow64Y<_Nit1Q;Sdamut!4*G3Wmz*)JesOXUutVfjqX(IO9M}j<V9=P
V2)?9%`~Ts5w1pbI-2%@;QVM!>tL0#%hVW;4gTwuNs=}S&Eb~l2opY&?bV~G9TZ~I=1+ltQDJ8NI|2!;EX(JA=3!j$c~Av*ac&7(Ud>_1n3ZYS
ELh8Cy*Rp@6EBq3A>^GLUFfgauY-XnlQY&Wp*N{DD_3%~r;8727WP_2gkB*u=J$?P<kk)H$;yb8aS2E~`a_`vJd#^DGR$KO7-sE`jz3fosur`+
G^|PjV6mJPw@7zEB}fA8QWMy!QrT_ZtGg0#jtMHRjJ>U%W%}|YqkvF+hVj&t{qkp+;!6d)-wR7Y5o5=3UsjPxbem!jBU_1sf$LOAZT0zaS1bSu
C8PqYxK5PbQp|LW7o*W;6&IzjaxkRM_oF*-qUK#YJ}>JK{KyLvF@M0O5P0XX`+~I;HlhTAKs9r_+U&^@f6EH!YtK>N>}ImvN9=l1nK3FF^j;ez
fZA<*0yO)ok^SkkPwPD_FY;f?`+);f7>`RR35Rw2@I3r`N+4odec)2<nj3JU95^6lwXIoQ4@gS8hLqT2DfJ%V)k4nFkF~9gUDVcn5DnS&A37y(
(yS3wm2d||(x69F;tW0e4$SuoKyzs}8dKf;+VC2Owt{#j=PIL6H{Sb?p51P}@EGiQT!qys)>Y9>52mP4v3NF1@j(Rly}T(Z6)PBFQLkcyg~SDl
pL$)mbdC`Kp4DA=AE9b(cv8AKSj^_n*PB7nbVR?OW0$H}zoF}o#xzAwgiN6$V+w?sle8JKw<M|jp?`W!ESPe5pJf=qo@!ke;Hrx<GA!3~NhEVS
O`4lu!nxqQXO2)GcI?Z3k!`Svg#=44OEV#%HG9(|yD$FDIxO@UA!WQNHs312?hIvVYC<IXFo$rNcZNLJk40dchGti_J`X?JM8EH_URq2E_RV$L
%%9EbMsskbU1==EFrxZE$ahK4q5dWrPH?X&XdLWxkRG);rIo}cRkMPE7xZ1dyK;VyLATwN80y7qJ~)C=UpoD(&+<6zDKed^>a&@NJI+P9(1XG^
#>Jx_rS7wuDQEeD39Hra%7!dGrrqehE`|3ZI&CTPNCx3UTPcdOQeyO7l%)Qy1bWJPJxkkFrpzjhxr$q}L)xy7hT}9l8h{{Ns9YP4`>Mecq$=d-
h5xqM$9|^n3XWcTFgy$SC0dR}6a+C;ha7_S=;*;}1n}nwgO4!h6Sh`tWV<~<2(xa9g8^z-<=W`D+myBJin!~n2rcblht4r}lZc=gT`C)N#uTQa
W!Wt7J%3e)2EMVH5H-Y9m2|SnQOxd_)Ev4~o&Ck_mLQ@-Q2+Q^^$*kes#jHt#FpV>5ttNRSoffCt=Ne|GOerPRhn)EMJiz&CosKhB(Fx>lQHFF
+o7lpe^w|@tlwNXKNJb?og=+Ok#>8O_kb&qUtB{K-Vdfd;#}?Ct(OPs9i;jzx)p+2dYp`r!>leDE8@n|eapcHd55{0EiY9xe7f^B(c^sg$DNPt
+|5GAJ~=%iI@+Fpwn6Ig7L-RtK)iVe^zc0&8r-v})ZW7L&8LqZKmFKp<YiyYSv?_nvHLLjLv(=l@05fp_v^OyBYFpv^v{T1s`YQn@~<MB1$ccI
)U%W1$2Z1b9f+qbk7PIOM*^`@uBRJ!VkcR+aVI9{(_3|8Vz}P0gHAHS=xXoyOnP^be?ECLzdQcs<p5;X^dZL48z<S|&xzL&*j#yJb<QuRN;?@J
<y0s3VGuj1HaT;&vTk+r!gInP42u4R36v~txs8<zv08cOl;Tf<6AJWkL#{|*HCMBHE6(N1QNt+Q9L2e8hl&dGd~0s!?HHYRLf0@oVtbTW8+P3u
FgM<Jz-pNE<L{hg4hP(EDPu!{$iFM9`R79;DNWTC1X5*bdgsJR6U3W{ftqapxd?)PiXvV5?@XGmPtXh7VI|@EP6Qz*ApBhkh&e03Am?YRN;prS
5WvTp#9$0%j=EMX*_#>eRSS^?-qw_lD5^9yRF2#*3bl+b)dcVpEo@n3b{n&6lL9MHT}XnitFqY^Y7$9P)rbaKb(|fq<yn8)!}$8n47Sx*s~x^{
)FcX>s*JB3Pn__DPM|!_f}5K#c}}|Js+}v@ZmvV1)yD8oj%LOddUSM<-z%&pA8tH<ytA>@#(2o>Pd7iuq!vqS^?GA(fZ@WQZ#>_8(SG*g5&ZY%
_9IT$fp*apY>Qu;DTg=$gwhASPgDV)iYdqkCawTD^>dCeeULI1VwCWs1fS$N9H#Lp?+!aTRD(`AM71B2m7?vd%qWG#>m`BRby&_Oa()>gK1SiX
g}cS`!DbjRGu0Q;EeuXFIU8ER=Fp^(!dqY{F^qN1A=5FwE*X-EUH1+~aqXUF`4IL5XN&eAW1t90&Vkl3nsGL{J07xWc`bTI@yFC<okuau6z78R
yD^q_h2jolST*d<F^`lezr4T6WHOG`znG~MJtPNRZ6Qusy10R7HJ%;n_EMp$6IP4$6UH4XjUjwR3b@fxTS26a0Y_;Q<K{_)uGiOl3-mnb<Kjid
HkG6^x5FoLlSpv6y`*m&$$<l#_ED@x<#|x5Q7HRKsexs=5hWp5iw5`2D>X@JdDJAf=hd=*=xMd&-+%*=z`xBJash{bN~*T*Jwx!gcKQW(J}s)T
YpcGo#nTmT5tEgMz+^~t(ZHW^#XrZ^tEEtaPzqE@e9AYA%2w(mIMpkuR4TQ+lk^g}Jq9V<AaJJ-(zxi{%q^~RKH@>p(+JxfV%%NFI;K*R6Oj*l
iI0>U$gXG}bUo9cqKnHFCP9To&Sel}d@76fKsQ-76X1gVPt}Pn)bf3^wLK6tDp~}2ujqvBxOe$UhOA&yMX$2`(c|~vKrL8jqbj|#j{Y62v@EJq
F>qAT7d>E?gmViRA$>1;Fg>Rz(u4B|=s!qe>HtgP%lPxnZM36#`m9QoC=)}4EcVe7g08i*;~}Qe#MDa^rwc>h=26l+OU~h+2pxeJG1U?gH_M|5
BR)(1X$x(s5^pf^U2x!ActPpo)3OYS6oR!3rlG$snsK%jv1zG4F#jMN99FWljCo3yv$HbJvE_va5ZqBy#T3QEv$Q)Chw$o%4mj11pon!QES%B3
zB9DpoC_vJyp@Vvk>bF?I6SJUoENaw_*1gLf6yufWV!OV=&=0nQH-c=mg}C66C{ZdckaO=Fuj`sf!Se$RW6%c1`I>PS~epc8*o&mXSC=SahB54
>#sm50IB@1s1Cy%X*qpH?f~OWsL|k~b>9o7N^*09b=@CLvEw#}>%=M9x%8@L@|8kR9qR9cD8Qn>&CUvfq_2(>ni*Wc8h-E9mJTZ=+Z&$hySoNS
RBU;Slllwphv|9DLGcu5-u@;OcFg1>_>M0@zK2@2afSwT%L4hl1XBopOaA3}BrOR<A~_8#YKeerahhF?UUw~Hzx(9*p&$QSWHe@dsCv)(TtO?p
iF1`kX=+$+{-l0Y<y{@0$v0l?Jl@#ih=6RNhOyaEu;i$KA3fgM+I+-8xRK1Z#9SrH^~SkzWe(uHbz=f^B_OvP_NMu9Tx?+M!<3Cyi;am8$l;}y
0LX@bZKJ0(7Bl!=rNvMjulilHyjEJaEv~MhFapaBcIaY#`dckSKIdVa)vTMoM*!uc=J;d!VUm8|iF}xN-p#7E1|>>PgpzR_D7@|VUx5K)cPpTZ
KV+o>Xl*8mh+Q%ZSp!dCt`_=@MK=o+DJY~~Pl14L7GmgU%$py7+1!?)*)tAu=^5r#7(DjVy3?6a6E7o+WoL~aBCHpImImN;NMDH3-QbK?9rbpL
)B*)4RzkF-NcO!f4n(M!;=`@WGk}YwwsOcBX7cF!{44GZ^9lV)SFfQwfvNkOg}<?R(Hxj#41|^2=6ZGB#b!jVzdEMO<3T<>Jj^<%iP_So@YhmZ
7uD6_!1ze1Uy!wPGhngC${Z1r1k&TQlV+!BxA0tRRmSS+;bBS^<xnT36hTa5=+2?EK#!k3+<J+|UHW>H{ktn;*)J|m?`jMvL7g9PaVUBw<0DDT
I2>Wl0qo1SUvs<po*CIpD>n3Sk)m3Xuq%sDuS|To+DQa(G)MiV$3Q)BKEf9P%wR+-BQB^nr38hri1#I{6`}&>OG9~5Lbj0b#0-Wq+>tGE@*0~o
*BFJ^-;|bdqb{PrcIu%(KI}ON5Z-BjZ`AYKkd{z{G(th)PLv#?yD&5kg45GsYE7S`qh|fmqNH@xr!e{~>2Zb$+qeGUoc|EHdt2=~O6ZdOax%mO
bz`Y`D;IQ)6P54o0L~;%8ol3umJK@RfT*xX(^POhN1xuIz>p71%i8?A){)@8(ZAW<YOIaUkQO#rS@BBMx9?0dYj=bKg!R*_Dcz!WC6#h3yM--j
NR%HAHk(o68CL-+&gCx37GpIPNEJ)D6iGLrBPvGywuF7I6O6|gB))J7Jsoli7gkDHl53f;S=1WL9^jc^GO$tV=|?4~a0bCm(ZZd*Ul^>vZ6!$O
8w^v2VLne5s96;j5c@R3GP1G<JyBzexG3*(xiY`N9L9q%Fv;0g?`k1VHh=xl+4+E{CvX%ep6}-2A#%#XuEzMfc85SxbbrLEAJPL{lV0F-HagB3
_m>TFm&126d8g_pCn+bfn`<hRW!>m098gzj^xFucN}!d7w(f(dgYOuLJ8{QU@`||+Rn9+sgp)mVE1@Vr@jN^++eVeevSBHPy<HO!y^$`iU%h>q
=GJa_Hi)2iDA^FbDWH}E)v+8K#nECNX-rnkgc}iqYiRfcDoI=!O?2X-ibV<cq6d(h9Yud56L1;)7M(z<tJCamyVTSiVXE$JxKaY>KAAyj>)z!a
ZMhqSSvwZ*RSEI!!2?6s%!O3#C$D0fkJD*|2Xwd%X<*OD^j-<x53qRk=Efn)%>`k<julvx*`&Xa9pW8Pe$Lqtr2HB<4vn?xD=<}vahL>mn%<D8
;)(RBO*KGc)F^W7!{?o5BsEGXfuaKC6ySQNA4hyQXFoZ}hvS1;r$1IexJ%<!)NQdi^X9a=Il^QUs6U79Zc`uDex<k%Tm$+oIm1Os(jaoIxomYL
;rHCcL)0Nv&2P(hp3!1t%6*C;)WFzk;Y-t9vA~%f#7)e-&<%Hv6m3-w`!`p}w{F_QaC2Vtx1yOCrp&8~vDgjF#J;20aqrfWieCOsP%)gJWs{E1
Y5FOA+NLjlW#Xaq24Jj@Hh=Of4ne9IXI-;dxEvg+YPX_<rgKD(D@v01<o8HkYgA52c`2MD+n)2h6Oe4_HB?1F5}QXtu~-nZeVBAGd~l1Rlo%n>
GGZyWfUzLnv|t^OLxOVCyurVCt6Da^3zh86Z`l(=e$`AZ6b{#ZF)lM@xx#d%@N%rBH0#}1f3shWt&AuEOeotzJ91U`fY8y&uo!;fa-qqZL>Gr$
6B)O6^E8Yf+?q4eahIgzeyDFHoB_S>NBXF}A5AIoWjZ*`#=`-cb4PMIJ;_l`55*(-TgP)a0_5!$GuO$jVnbVH2s+$bKvanYbEJ!A^xE$F7N5mi
)#%o(%7uiC7b^}gE}M^;HPz$W&#2Hf&uYee_=AeJvbSI#UMn4$#rC=3V$e=fX>i-}=<laz@rIx#NWYtG(%_2Z{Pux-S>gCpZCrI8tlJ)oNU<8N
<K$ty8G{wrez(}BtyI%#DYOnLw7i}~^EHv%+R~vL8df|NUqL-gR_n%>bqn3|gL$#sws%xo8-K=by=!684mOSS5U+zn(yCzG*Ruzn8_^EYXU&<i
H*OJ(LTpRm=#|Efg^vqUzoSy1dKIq)Rk7JKU=5F23RkcCbpY#6+aJ0JTHw#dDN2!DKSH}Mm<zI2Kczqoba^enJ~U$(;1&ihg==8=>%cZNdu#L}
XuBZdp5rT?2U-4ZKl8a~|13>Uf(@mhyd~a$dQcD%7i|!53FUha5XRY%e}ru*^LxbBcWHtt<D>Ys9*@>vnR)wJ3-c!@MK_z>XVf@2Ju~E0^J5xR
1Um5El-V!{ZPUnK5F(s*>%JcKc%}Wp%|d7({WPp7^&HD8pt0F7Z|_{P;5V}X=>s(s4Bc6r%9e;p&yDj#PR<M*084Dq)Z`2KDZHyP%#;VS1aS~5
y{APZ7nFuUN=<s0%#DBL)4s8FAzF6Z*sf^3g2Xhdlw}g)k;SGZrU-K3L>`3;Y(AOe-)Xt?*#f--sDv({w}K4K;yR2&VM-1y_%}d8(rVOfdjIZ_
E^rH7V@3HS89Q<53lZIQX!zsdbld{c1Uxsa82{odt^5s>(aO)tcL^{-TdrVvZsOY(E#@77G;}||Q<!49TczlWyUBUpTKjVcT7Nj09OGq@jwz?X
pi_RzQPq^eJs|Eo_S*)kQ?GO23QMX+0Wj3W-Q~Pk-&y(aET>lqS~Cy{TN!n5-ljF$aq6|RvZV};c`@#5hBHBAGcX=Gj8=Rmws)tPuHlL>v@*qA
s}r=*JftkkdkgP<zW5$Sn5LMmyuUaXy{Ec&-WOPxw^NoR$J=cK1OHM{`<>wHSQQt{nRsJ0%i2kLp2vmQ+swJ?rO<!9ko6<-Sfsh%Rg=XRjRrn5
kPssaAZuUeX~~+qbj?YOpf7sdU1%!f%R#Rit&q<nABgs-GqH-%#c@SK!_r`FI!LC5eD-UlgKnV?2s|>}g{O8=<t?mGIHIr7y};cdN>1l|!og{!
6lqr0&H-m|KB2|wc`f>#q5Z4(iQ$fuCzXv?sCMAOePPiGL4IQq1w2OQ)@kW1kLB;~RYRU2q(oKT=AW})7LYUEl81%8!HdV+$^jY>28!BxiKx;4
^zqh~F1GY@SoY-E)6LJ@A3fgOdbEvbt<1U#$}#q(Eh@LncaIS=1uoyM!yj{DfI;Jyo}|eieF@JDqNE+_9>~e_hdX9jfUD`NY|<t(iqUv@h=wkV
boijYRE<_Kuy7>RboX|pRlLsDSMii=06cZy4g~K+lj*1jjIAEsN=hSi8pw{DONt4(viK``w@|0<L@q4tE1g%PlS+k%-3bypGr5a`|2cL{Y3+*F
BG5xO&y~yvE(-ewL{+t5D77&@*jTZ6XQ*jk1d|eRx-6VgjpO1&CpAt*bfe5zY8aK{#-u5lo!RDf5mck;m7uE9oSHHL_c>}lu#J*)dZ!Q=bf^6h
XZO7dtYUR8T~e~~6AV#8uxm-TI%kt>pRZv|=^Ch}@KZ%2a2F`_s-sCuIDkP3T5~=Mai6x(uo@}iRk1SN2bdhSwS?!eP)Vv%%O+_b4vCv*$vX(m
c~Tj`z`G~=+GgZ5oTwn4E1^8^ZJvh{x?A~#lGAhsKy3uG!QmsDfYm}-16J<CqC(p8HP!={j8L|fa%OJdHUzC2-M+26yD)=^HGCR#I4c>c8oA7O
HNw~tC9@!cy6YEJ&BLXdSErXIgPFKP2_8z`JPEJx2qC5d_Q-@w@GCv%%p5bYj0dxnUzh)U`Ss;Dm%q9E>hkM1KYjDF%Rj#Phs)nam;ZYC<(r>e
etG!^`24dsKWPGuPtPw3SyqZ%cM*?IiEkF+DLE@XrOt=Gg{jkwn$hJSFTal7{O#p8Z+?3D`^#_Vn4%6-033IgA0mU6Vy-!o<#4tE6Qt77e*@!x
3B!L4|9%5Ax%~Czw=j=?fuG+-m%n`T4*<S@gg@}>n}2-scTlB1-yCs2VK2?CU3h7(M#mXCGwB+;&}KiF<|FP6aappu<19oRO4o=>`qwu<C;a#Z
Py!bA?VF!Puc1$3b(^*N;l+DYFM17AvOX4;8eVSN%jjH2AL>(hjors70mK1QOCWyvJ3!@s1r+%i{QLXMFQfP`U#oF&nw2?rgibO6I3hSoFtn7M
N?J&HkX|6op_&)^vg9heLH2bY7VMP!Y^j~8&4mG+-TzAK`3hHufcP?kBk*g$#NS{3?#<8V1<kkc{qLdCuW(y`Py0)7iY~v3-uwip!5^XjuQh<K
yPyIC{@t(0Sp;?hg};Vxe^l%F_VRb7>+uDN!h-w-&sxs^#WTbKZ@e66@+DRJZA1r<!ShXU0R{2InSD`CnK}9Y3Filc{n3mKWMJM+z_zs1H~&aI
{K_KDa#_<ksmj1Xw$3)z39xlW;FNWo!a+2wgk|+(vojTU7N(Q<_HC48PLbo%l8Y@#T@;v4%S5Pz?Nk<JC5)yLgFS)Dvgwi3DqY{!$I0@-7BMR6
v#P7Us&sn=fg&%Pe$|-Y;OJG`C~qD{Pc5tJEk*uxr!3|?#^h9ma<d|(4@a(I#0n!?mISzH9t!*4slG!a(eEU8a5WH`^gB-me8aedg~05_w$%&q
{-+XH@JhQ?eiCeV@O9ee+nM8+En_C$BxH4jbcCHG`7MS`^NcAEbvAUP@V6gN1|+f5lL=|8bx?GAJ8wnyZ0XQ@p{q#qOLfs|5PMsc54-h!%*t0U
>K&xKv2O)TMFw7`8q%3KVYTLrsCB?;4y{m42bs=jXd8XP8p!v<(|D_Ckz8@WdHhT&zZq7VMh3Q_x2vXzyBbrxV}2ZV2(!3JcsqVDJ#U++hBH(U
6dDd?JT0}(^_XLM@T<oh?Jw^<WTB@%hZQ7eee0D6Nnhxxr=Z}_Q}omuBRf6~={c-7Ay*KEszraktgD1m9IKF%a(Bd#*OA+=P*R|-2u1kf#Z^3W
S3ItnM7d2j3a`d4y*u*gcjKpR_hCsM*NQ<(9D8p&TuD_(aZTm)tJHop%mxy$PnWXALeY)^&9MQN>6qhp`SuQC+oq;hsn`#GR@6?-$rSM3&xUbj
I${=gd^b}5s?>q{vknnue<a)-!mX)55_m{dv_hus5$GzmubFTc@(c*yjD?6}R!EaIwK!PH?O;38Os%Ha&U3x8Kys&L#VGIrbEn09S|N`#eD2ue
m{=)=XH66DJDiwOC8fk}ICY_wqJcj<`6})7lX^dRgWQS|Mn!d^qN@0#tEBeg)Z~Iry(4O9hickJKJx519gl%5_)WySZlzL~1Z{zNpd6wD;u3Ym
@YhB3Q<dTCq+5bluWIa%fsd{3gCjS&%jmWkH7e>=u~A{8RQL>MRX-;dVW)FoG<7IiIw)=`4R%`@j;#Yu*Rk31>EL8QZ&<W0owh*lo%&D%;zEWF
lei)gjZ7iW69=;<dSRvBDL$=7cMK(7w2#H2!F0LoDPImoyu^;~*vCW&QktCDw`_opqZ@01YpvP&c=Tl{y<rPMH2ffkt6F?*mgb&>H?S}arfolg
=f@h0+`K}jlC?xt*Pg4X$iF?LGoks~4xXy7s!KNsP;hi-YYM}d2T;{iy9*Q078P*Rh(=H3juq^k(7;MH)1<VW`hyEW!B_r4@B)T9pCtVemWa$1
S8Obn!3r!s2_&4Z^s4tJhpm{4*)#E^LS{Q*Zf|>YYYPQ@!OsD?J@4WxtRSeuPJWVw?<1dulMDGQ8&KO3RcuQ|>Jg7Lk{qdt8l-e)-4Ar#1I;HC
>|^X#5ufMGtuF0%Mz)4gJ)*6GJo?~@Uz_9_&8SZA^Vz`s5IjZ$4BMc6*R=BUH<RitGs(#{AcXe1HL3r79kI;%bSD}i26J_C#3d~pBE&%+Bj?B<
t<0hnlvuZI7DxyW;HlUP#gF*6ds^U2dn}oNd2+fQ+%vi(_nx8M4BRoWDz;c)pGwmwu0!={7Ksa|nCNEN8i3xVz!y4n5$@BhO}ZqE4bBkzVLhka
kpNk`l3%JbLF!<47Rr%U&ipK+6YMo@DAZii3h8Q^wt9wM&;#$G!MHwtKp&z<Auikv=uZ*U(9R^si2jpF52Fs{!yX1>lH@H_jupWBUNt@mwdg5@
Bbp4SAV=q%u7IMXIDz%^tpApw*>!Xjo&rC^VAl1p8O^>DTtwaN)%Waa_SJhW9<VFr7QLl63Non$Egcv#j~!u4gc_oKT9%si#;PN{JH{PKEOgj!
Kimw;Jrvi+RYOW-#G0F$-FTW=XBVL22iNJoiX=QHaFLi@CbnfP%^vDtnwXe@C*spomVyx>gOQ)+F`_u?8<$=@RivEaRm8JEbA_j`?z%V+q;!4K
dmQ;G(SueQD0_tVK(`hF={Z#-PP_nf<sk~7|A47ERSu0uW0Ikb$!*WIccD4ZmBof5CVE4R&`7#oTVF5f+H4u8Hwo9GCttKq{h)=s0*UmEd3r2Z
uafsM6<S)SKu;V&Lj|l%d%ZS=!B8PG)FVexNUuu&;)x`K-7Z!`zM6@qqIxsJk<O(!b&gG-{k%$4&m4f-iC}KR83ybgW}8>b6w1}Go^u#ZHN#j|
Apsqw+z_%*I2kg`w@7@+H1!SwJ7+5Uo1xKf%+cEy%bfE9-CD1wC7t35`GBll-5n+Em^I5F+RWY&72P}Q*W5r#9QVk>+RC*L3dPmHFw-hRO-Zm+
YQ(XorKJ}lE0us_QBYk)5qT&i(A~nE)diw%(h|FNww%}VUJT<M2k+siI6NWG&?d<zsO!8!SL^9)XX)uJg+2;!O4o8zB|h6>#|>{QuM9gaoQxZq
SqtdCrgD+vBozZT+k5drS+pl>oZ>bOb4Se8b1_qJq+sP85QrQd2pSz&kcDH`t_PMjE0D4mL)p`D>Nv`-a#><2v%s!`DcdoW`RrjNCv)(exXG3?
24+In5tQfA@o7wkziq|d_2TV2kB+0^D0Y`<Wx+DGQ^@=nCG!<(WZyKPpifo4A(dIV8Ca&#&&-Om=aE|P<torU{DpAEpwP4>?rhWy5bxei5EzyU
&BQqWfwz4s>+ydxV|P@(v)DJQAx^VkOp)WW?zESV=g81HE9_P>GCk?P@}SYg<7eBdLZI<voFSM{LYTlLlb(rh&A)fJ!gm&!OQ#G}p<X)Yot}op
csk$@R*SPV!PIg!PFZQ!l#(`3+(Dp$Vo+5&OZ=tU%wd(Ffd(~v$g)YiWz+*RX#Z$<5c`HYu5`p`q!$@q{cs+@YDpg#G2l3{2bp=<6H=hL&YWy;
-fU{0aSsFzduC;$x_k1LWAbj7z=Pc4+PT?34<=Ux3o{1@t|kJi+VQG?a$<Hs&RaUN5mi;^tu4j)XwhwHs!S+Mi9pEBxt+esC?c+;9!4Wb<?WKU
8l|(cw!JtpcA3sw%XKxlbAaX^y&4VDSCclP43eqV3=iWwmWQ!|%Sydcm_Kcg0=Ad#M;}9~gyAa~^Eop3d$}Y$n+<Ir8$h6#fedC|$I}VErNoG?
I(?f@<sDKM@Fl!4*$<f6l^WXJ*to8g)QeM5UVUq#f2~yDIZrG!*{xwG>HYiI=vl20!v-cbE^GX@`Qx9sS)b&5QyWabN)7wm3%8iM^hPOz!$B{#
0ddu{9S(60j)iKZ9d%v3e^r?)h4T$3<AZEM888%@sShvGJWa-(<85sf6>9J2tKZfyi0ZEbaIeUAjL|^&{N>?BlHdS6(lg82a*IDd;jgo2Em+)7
POKBlDEWlG&A0d*+iA#e)34br<f2hc<jyv2<_K-NwXwa^e)##rt<9$Q)~iiIF_YZpqmMUP-d*MoPd9h0kCGDl;j^b7J$|(L^dWy<2I2V0#@}!P
y6raRqN9<Z5PEsE`RL{I%{H`qxwDC$zW3_JvF%`*p+?47WGOn?)b!Il2icgS{d{%PW}p(jf0Uvoy4%g#JuDBShkkn&JucmxiW?Y>ho>2;Kc?fJ
6HvsQ9u_LSZH#C3R4opajIuWRz*dTL8Fst*{1b6eFfQ+<>W$#dK%_Y{fZ69ZEAG1!wi0S0=CR#@y4Rf?!J_l!x&?Dz^LpX=K|29k@E{q>2y`-F
k7ykWXK&$$EV16H*PHda5nF|WHjaI>rl8!aClv5)Qk(o3IWN}k!A~_9e{MPao&Wec9RZP6?>wQWS1Ad<^$|E>e|9ZvU384?HuYD^u`#iq?E3hQ
rMh)|o6BD2`nxRZ@4La*!v58)Nnu;5*@>KMS=Y<ujGU*fa>Rk{Z#adbT8~Dn9cJU4Y`SK?u7vf`ymp>MjG4yNf-&8I8NL;mk1^?Nsb?@_Usz!k
R>5yi6m~GI8^uOj%%b5|xHqSk^zQbN_ohcyd;IA}h=V#EJgu0h-qcf{3U%dGFLzz-y*EGen&Xe;zRU*uaO;%y1Y`@j$&?%l6lv*eha)a@6;aqM
;ao*6c2H9F`76=_GBPesIw#9&r;U0X)jmybqd|Jqmdx)?Gxfc+VNazA&@T+CsV)(ic+vPV8o{tP?Wcu?{P~Jj?WL9DaY<7uD{Y^T#%a<mH096I
%6*(AszgZd6O$4(uDVzfO46q9lyUkaj_2QIl_#c4ZF(G}BAPzeW3Dof)4&++{#^w9*8IVWcS5L^(*-6D_FpWe?cT!E^e7?Z#9BbIkKs<fI~);5
o{|z?QL}tH8c`G`GPWR<G0G?E=sSZ&im59OdAPT*iFID9+RfU^;YD<i_J9EPvq9FM_M_LT{e{;(@!DPBjnp89Ckzht(A0nJw&xJBfniOLdT_^*
UCccK=tlX#?nX<LNy+dtET1`PGVVlPsj}TEq@EhkTd;=gqGjif+zLL+MmED7gu+v_LLs0-1BN%}jpOOxRdc&bHu13E43^h+#~K(8E20m@N!mk?
+3d$@_&AiHz3sxqHc%gp6T)N=ct6EHn=qLPCzl!ydgl>b)&t7*hWAgO0|9qA0bLLC7LIGtLu4?!n5wSehU^$xjU);<zI!2rMbHA)^B_6MdSnfZ
(g%5^tgj1I_`++Y=TT?~?F<Dvly!+cG`+LMU%-ZraMLBB%1A5O_yJI3iBeWcp6uJEgaNO6zpV#ycFRl{AE6sGH{C@jl)C4*h4}^tleVOTCQW0A
Q#7`#MDhFt33-MGPxH!z0eDZ%Yxm2@WbthBA(TtFDvFZQM8#6vffHawG{hO2XJYpv5G&vSmsfz-agw(kqwDzU^brp5t__>#CSmRMb2WznSTw_X
d%&ck;F%$A6fHex3Lqic!uh-%OVDgkjJ!iPyM}2&4$=e5YULM7_x*wxLk53}ub_~H*ts^XgxTz>cY~bmp3(Ho9Y8cmPF@X5!({x%93QjYoNd5y
&{D;Q_`*;>ba&-7RMS+*_D;U<^0)n(Byy0+i$<{(P$r67n58sC?S*TrT7C^0)76sOP|?BxIi+dO11AKkdLME1J+`bVs@#ykd1%~u$W_x)>&#;>
3FOd33Rgz<3d3b@uWu?DcrH`7DJ5;Dw=&FtD=Xt?aXmh6p~BpN&^%iTWj5>D(L<q`xD1wD6jfqj><r*Xw(S6u-T7r@#qOdU7GlTM`VDQUgrsf0
0z#HaI@`80Yh%OW&0i%w$ItTjZgY8Qzgq0N$Yiw2c#j}w(JJRT0#<RrEwmK#Sd9$#+j5y<Ot(87cha0}YFn0kOaS1rN;PDvNR}ZigRuRFzaK6A
p&BI}#Obulk8)mr^C&3hFuGB+mQgU^rlL(H6%yGl*gz0C%Z(7EWI7qPofj5%0pu~r;Ebckw4#tM`UWQ`#5x2HjKRy$xj_lp-v~0JRCjum^pN#G
Cl5igDnAA=@CYIM$}50gzOa&TeUyq&(N4Z$6h|Y(BMw`0b`M$t4<s-dCf7Xk49q-OX#+F-uC1@ay$23*wTv35yhJTe__2siV3c=qA1E&rgcok6
+zE7@@na!h3JjadjP3MIqe7b$G~4IG*_uw)eescpeo)O7qP6~6DjwGo>)ui<f554wPy{4(n0n--(;XRQ7qCYu!WXR(t|T%=kqD-&Uw-FeWJ{#r
QZt`ZeMC$c2kzGr-~2esg*c;y$7u4LZJq8ahuZyW<oVB1VZo<%zZ%)TvsB4-rrocW`z6?yhOyGbK3v~f7{zs`r8>TcE!0vzvs7*zXdV503EjG$
wUUCHZyi;7l3Y}=OvhZGSCmN{<;OF)fiUVyQ`tTebsjnPnK`Ko(N;@I9;`l80s;IYoQHq8As;NNrM$IyOr|3GS{tCUg|30lu$x8$@>R>zL03H0
xF6S5?Fs`dJlY(<SxY|RU8-+q`K?aB{8V~w_$h9#Wc2}kS(Y9;$Pb(cC@}{u4qLC$hMZ-S<Dz*A>`anlx`9GO&ip!&(q><JTBXmu1e_k#*`~#^
H)A!LDM8JYoI+$)K~_ni{QKS9N{YAOl~IPqz=@eD&3kz)mDNtmHQ0#-KnShM)$V>qqL%*18Ym`ZMypY;zm>hRq<RZkPu>vgwCiBV%SO1wfF4C5
kM=^%U2RB^jSgI6{sm*TGv*vMj7d0-!(|+OH-3HlHVsU%M<(UL1CShuA=Uz`Y+|)fWQWhQw{6&6W5b7JS=hx(R4u;sURO9F`jZa_(-{2CNDqIp
<m@YFssSOQT4YqJ#Y3g^4jHuS6-{T^tCDKRg*$}2+MF_N*^pqS0N;S|42FRDvgsmI<sW3@$rMO67e&Lv2$P2y6-TVzZ3gK%5&TLGm=B=&K>tx?
2qmY=G5K%`lpk&i>8llq?%4`9@_exMzDeT_Riy5sj4;XgwTN#qbALtj&M+iBeqUcG<;Iiz#=xDoF&c5qbJ3pMYDOlT?f}*?u|DWPDEf<GD8g~B
oT%CMBDMOy2#`fRupN7);sswRw!34^rWm!w#JbeeFdiQI6Q?QPTPTZbaz7B&Qt+bPL;b**1<isMIvArv9&3^g5ZB}YM5PF&XN_p+QwZdccJw%n
l$mH06Dn|w68aNYS#>a~;&2#q<uBJ2=Q6Jh)ec2Y)DG<Pg&up`tZE!@b5;+=8Ov)i9k}{`i?kFx>gUw->&Rx7C!7`T?Og?WbHlU*=2nRDv7k;E
Vz_ox!yt`1u8_pLp#$VpY7{FuQEz}Br+Q0VPX&ynS(~0T7^E+gpT=<EceSaiO`f$)AikK8(O(VGY#S&ZP?iI@G{)!JaDZ5bgk$iFv`tRXw?5z8
2Dae@h{n@r^v4HL<5q+h<`6T^W_Y#^(oQmk^M;2{YGpu88bDkQ0D2Mjf$q1c{l|Ylz$!I3;CLt!4Ex2esuQ{u=;4(OaOmJ*!Zze&@8Z?e<KvAg
#JxeO)uU01SAg{NvV#=AL$|!KtZx<t20=q^V*=0%ypN3WFD$i7c?p2@!0aAuY=64Bv)u$>9RbN3;kDPF;yno61E<!T=4jxs@$?b=ItH+iy@NI>
iqls>#d>%j!l4(p^c*2njndjtErNccN!lObj4|EpI2jz_^>s)juLHz&v76vc`e1s_f>cWIWshCFgURQimmXoljyzK1{bd6dr};P_k7)T-Q85lC
$H|0ozzAQ9gaBP&J&(;R3+*A|dM$d4&k*R-+#RN@nCT>x2mPF`_`SicqiF)upQLH`7Vt{b-XvS(d5uwpKt9MsjsXa)SsG7!2xb_9-rP0(2EfMR
+VCqw9T#gfQYeDv?$wT1f_8Gbu^`u<(ET~>b+7cG@U8k0AZ<xgVG;WQvX*#A;buDp`u?`&;P`*v*OT2F&_CD)Ci0BTVx|MY1LKyI6EQK?Bd8}7
`l0PQR1B6-5gtAYuAXZyM@4)bwTFik@}SKoJ60iVWw}^I0FEX8lSCsrZ((IcVsXpd^cpkUXxk53;ADvYvT<Vi2n7PJ@~JRf7-DfDrmt%WHBS3U
HlW-)Vu-_iRK3`i>>K>WgkJJ!9+p^lcu4;37`)*&TU*?rv0Zagto9*=;t1#Kbv2<B<%f+ytT}$6BiL!vp*tLr0Y-)aYy%x>6fJTE*R)lae$Wc}
iYq5pZ4YG4F^axN$3Gnmr$@(3F{~Ui9?dC7o2qr<Re*ChY7!gh2LmiY(P}Z?qL$3FLAwOg#ps`1*z{qd?g&Q;=g!3!COW*R-PgDDOTevabW5rK
@oz+tTU3Sc;#Tz*azD2&$nul12|oZ3YPH(_1&6vvdWXcFI?@7`TqX|ZD#qmYl{4l@S}Cf1KZurQ*>~ds&%FdUNT~s}X=S#8fhzhW4~J2Prci@I
;V4%)FUE;?R!Z@m=A^9mv5`{q!QSJkv@P6xJ2s4gMF$I`BLGWyz|l`=T?b^jfSpT+$f7jeK;jf_SyBQyag7kwV;yRX^d5L5ECT=zbc>gEY~d7~
|Azf?hK&f|4mmqe!4L*w*HH0h?1tZln>OyK*K?}b!J5>!|4erP_xed8S}wwdtK-7pB7}1Xm(XyW?k3}-Mf|XD$Lp2&UTFBmz?HzC^v`W|SPR>s
qET@ByU_l_R`5vD)gKejsFp>vmfC$tJB2}P{I#Vyr`eQ!891AQp<k>HXB`8t0~DUq+}w6;a(aMG^CKnn1of?t68e+Rzg@?C3%%Ec<K|w4BzJMf
tCb5rw^c@%A7>*v{8d5r{lXRxiOC#}_Z^B}pm&b&ImufB9eRwkgYRM-UzgEPK`{iZs)D`aP8GF~svTO{<v?00`sj!%5_xK=y|LO6d(qn6TiDd>
a32UG@tp4i?{4#;P@0?)-x*B@$2dw?>yOxZ=40YHsRQJXft^0E*;8nS0uxeepPAJeES){(fMF3ms|=z2K{`20#nP1Q+UOvlIud7Y9=e1NVurBX
=gVd<)nP$H9eS<Ql8w4Lx>-KzCFgBj!w8P5XI&K}?Qu2|W0<`K#uZCgN=R4>2}DW)dS67YMX@J>>+LScj6jK4zM?Bai?cYepTJqmcAT}@HhrfH
+hwQS+q!V<i?XzGytGAWZ4spkL10FS$$AJAQTXgQB`-$!&pEA!3{hY+kJ0jb3b*&EXiY^gM>qO$f}*E-rKNT`98A_{vM9vf_R)V*dh-7SJRE8W
4eDWHvRhiA_5p6^hqo|i0y(Sqlc;ly*OJkA1s%{!g{IjmQzNg$Q0>R*fMeM!T-AFrN;?)plG;zM?2KXw>faWsSzl2(J<aKZIZxly3Jx}2M;$t8
5s3fqlJONkJdo{T+DY*8J>;x%BFj}HI0J(LshbAuS>2;ICHQilPSl)OG;#F7Zjl%>GW+Tl*@n*+(^{*SNqh=u<W_JL23ugf!0ZA;^Pt;1FE(~I
KmNSE{e1J`wr#;`?-;qyvbiP<ZR|gHxp%v2>=2l$Lrpdw^Owv26*HS*j;h~Xe*5Mpm%qUzU~m2*y8H_M{E}1IQQpAcUH<;f|M2E-FTaHU{ylv8
&k=rp^Peek*teHoRin#aVKytwg7tG~^#@Gl_1|I6Kg@&$|47!WzidE_=*`dH{Oy~6qI6k*z=pqvHougiC50E}qod4Z-(Uv8FEPa;{<p^S9&2hy
Ie^8Jsu~1><3`QR<>`+7aBX1xlu{&qefevc5P}7M{woZOAO1m4<rkb^tQKAV7tC9REBzTK_ChF98Z%f8zzYEKC3e${sF!ar5g1mpy2Ta#68`v&
feCc?6M^}clDqMzl)dq1+#CG*#SOsF8II1CDI2%m2FOgJhwwd8QED_O{tuYbZz-AKA1{B!*ztFgtL%5U-<bdMTU-`y-0xv>e@l5W{}9od|EPX^
gG&W0f@;5i^9w+TZ{GZZdZS!}Kf#`;I(`PcAfy8<f|7rsTE7J#|Ics!{>?uLAP{C>Qu?~z=(b-9FobGoSg_C&2F4&glO)tn;V+84((7eM<S(RQ
@ITT{(qIu~X!{DFfY|vp=KrLneFezy8?|6K6gnLsREDYlGpzex_z--<>ERGg(Bbb29ezg({bHI7Cfw|=@y~3+USE2V|C<c+OW6%Vy02&pzJ(q8
8P3yPG-W;giqh9{LQg!<X5D}Ij#i@F(9=Pl_UR=Idr<L&Hsxy+)5-c)mH?}%$U^@Mef|}}{WpZZm~oE}HZ>t^|4OJ95+b#xFJVRhi=@Z=DSZ2i
&!IF^T{3|{oWPL*FPMHrba1g2<|zE8Y7!hu%EPZUQR5pD|E@d0*uU5tkaOC{?dLBxKYIK(5@u7_3uermT;<|85bGPt;l`XxEC=YKMYMDK?2<cx
Ba66=V>UL&#x?K0^}g~I=zX*=K}(@Xc^C_GuL=X^yHu91sdI?t`2koMIn+u=&b@12URnf6jd+hcnu5b4<sm_Nn6TNd)x=FnjJGmIo2B)eg!e|8
smzR5ZPMGy>O)~PIUpX)tIA1`SsIm@VItPbO>+qs(qO|N#r)81G5E0d%E=gQ`@h}>j(j*iG0tq}iJs0ie>4hW$2qN&ILcx_xipVZNG%=2ZQ5uT
8K_>VQsVVR71*ml9%y6*h+SdUgfhg!MP@}x_cB{s;ZNRqUTX@6s!_2SOmS=>J#<?{@UldwnzIGE_;X3zJONGvXd4oCOnjH8g+K!wKNzNuG8Y|x
78!V|n)J^xJ|?|&VI098Tye!zBf8C)ZT*JxuYN5}h>!UVZdGM2dt=UQY#()$W0Es3J@a)>eYwRTX9TxHykcH(lN{s5>FsZtBYdU<gT_C#>}D`V
HKo>$>MDo$hdw<hiGp58$o@~nSxatRl}wzNES+c<lW*50-L^Lhx_<|kr!#EdaVb(^qNqU*hwu&0_rGe12qvhfPF%E4J%GoGUkBzuv#xk)kAFgP
#<!GO{a2hz-SqzDbrxP8LR%1DZLE{o`-=8z$6NN67pVHYK>XiPCVcbLnw{eLOFNhRmu0!+Np7Q*%=YKkg_*n!eB3i$fKs4`;tC7*3$U8MMMm{Y
+UY-#?DvyqL?`xInWE7|Teu*!^qPY!EJUJXRhJiQ(7bn{zEYA`dU}k)bsA(O*)5FuUW%p=eJ_&W%eH0@wX|%W&bh}2CBcJae$~ijo9{%{y&q;O
t?SuD847s16v;N~j8upj&P_qlPACSH@2E!l#1=PknNhZ=VFfD1bW*disl6fbAn_~8?^Am{it0f{1n`+`#a{<gcY9vQu34bFl_rZ9vrUX<#-Z86
Kz>jo%qd_^(O@w-O@k<0%5eJrHP^vty3c~Rb2Y|cd@^DGIE~`F!!YUaY9zZBo|s<Mv_{D}_U*<?dVTx0)C5-kwgCO2;xEKogg7DzbYcKbi?~|$
HIjjJ95k0o>XlI*7OGhqwMX6#L`QJ9-A3Q2cAFm#z89HD$7rxRN;)T~6ZKmq9av$~ah@BVqv4k-Ae}dA|2w(12{?1QMisxdd1chffhq$cN0VU$
5Svt7+o;a4*JC#}qvmJ16|rV6vnUlnn-JU0pMH?hIokQ;#pd=W&$b?6I7BpIUPUU~AX>Xrw=H_|tRItzQDzo`PsNt`QMsM)0efFaw!FH|yXR-7
&FIqLF&*0mOm~TX><LD%a$no&JI(^H+7I-cln*bia2fdyvXSIGBL%E4@Uk>v*8@=vh5l_`ds<h~UlA90hs_=C((qo!mH;DwO%|;zK*r$pK>Vf-
Qg)?K$?NdnaKL}g5IG)Z&Ucs!cd=aIC-_Nja#LNH-G}2eLN{E6?z1rADg$w8ie>{?D?;xB@lb_x-L!*|bjV7*o19}V!<eubmVv-ikrb*CyRqlv
4(2-{r*ys}#i8wGp7Jvj9m&m&7h8`vw|CTl%2-F9IrAY#&Zgim+A+>Ncy@<VR3nmYb=q}J((ySsoSjkG+S$1o!<bE-*a;a4!z^<JIAoc&%u9V!
AnueqA>!yN1J2c{0Z>6#qSP`ems}elmR2c~VZjW@Bs{)-8!ZOt6tJcAxpv7hNzt9_O}o#u$w^ctTqICbOpau)m=@)vh-zETgIEK;S1ueQtFaTX
Lmi#lw_#$~(ZM)l-y+V!hGDyU895}OQU}VRS279N-KU?^jv9_X06DZuvqXw6^y+u@7`$*R86qLFn^-X(qjN3RU5v&;S1NFuMoYA}W63zGGB1uP
?c$1?qf&Y57y4y7d83{$^y_HUrsc#(<I&vbzWA&!n}eOqVO?ej-au_Mv}8QF84R(xtdx6N2^sjj4J-pATqyGhMhn3-bsi>(%K9x3-W@wTqY>Ia
yKoA}!&mLzup>QG_A4cpm8$aWQRW)K#c)0)`(kf(Mt6{Nye#mYMYkipMR%eYJrB+*^6@4(dJ$eMHaTPZ#X@6)xEbPX=s#<#9Pdm8GwL2OG1c{<
_gI=O^WV$VnE&QJ`0q99siC?OGT|F(4y(~|hBKm}EX)TC!Meq*=nauQ(a`z;+PjQS@dU}(R-zy>a3m*{y@l6Eo}pJtP+PfJe2pf`l&cmCV0K(k
xp<FNlkS0=?ZJ=vY*Re>>=I+PT+hG!bSz)pdD1~soMO-CSM_Y&MY|RW-zR@N{$XWTwReoJQo|eDF{`t_fv}e~UU8c^)kz?yygBH|Ouxl3uSSzf
p?~Xymvn!Fu3Zq)rMJ)N@%a1qBE0)RmZv>(d}3nl>IYmY8Lg9-3;HxwkTIX;Y&4~wXZvZQ{Oi(j8(BY_fuI}5WV*H_q1f_QKvPIZ-j}x%#eC&y
I^ZDG{7$6n1Oiek$ho(dM!dhkY}QbXP_ZMCE~pszRia<`K!@X9DPHJoq6g?U;BOL2YEJlI1XR>2?k0Z6_fwyjqnwpERWz`+O?D5^`_1}I9hZd8
F3cL2MiP7}0IXT49o@C+?yGY|hTm`@;B-{5RF!QIr(}0T8|?Ighk18N(O*DDxr;jD@!COZ1~byE;%UWZ*$hcJRpjHeqQoT}jeOK;)XqNJ?m~~J
6!2CSrC#2wIn;8Hv`MGYOZo@hBzo1PMCGq`)yQyF19F|Fu<gnS&mvV^g))97`EIkZ>b|%`t%8a|0w!4s3RkreZ-27!=-Fo!ptsUQcl2%^Js<YY
MfT|?S?_%DI6FFCv`?{)96(_Nb2Q2|;l&6XC_wEE3f^$6R#Q3<b;@(Lvs8wD8G0H(pCXQ7IwI1B9IJuZKL=#F$CHS{*XQWF$SK@w(GJ=2a#tv&
P0<4p+5^_)I1$Uv)3PaKT1Do;$;2AVH@TE#JDv%q%F?6tJ>}|}ha@SE-*w&~`E@**j9$&i`t$B{{dgIctM4lL&s-^OX6Ks=1{th+@jC;WF@+V{
i9DTjj@x~}RXE&0OEU~9a+D4+{LNL0wT;Iwo<DoBvt5lIKHmAfy}kAFWB7af@yAa#s(9<Uk^GQyw7;09V~px|N^|c`kI=hng3)^0StkLuQQr&d
Pp%}qL>nj6o<Ng1GOs8-I++L+O{N0rQ5s8i&a(1i^Wn1>kJ`^)JbS=Ox+O{D^4aFb&L^8MN)x$=?r?zQ)nwWTIP|$HZ55`Pu7FcFKGW3?+J$J;
R)j7D4M97P@%%LT6x9elRYWetUwJ_Qm?!=4142jyE?G=I(r*Gd99`GQlH))ZcX>LLJ(EUj@jn%}huS#FFyHua+-6$|J6MQ3Fi|}`pK+xCjnW4t
;+|OPr#N6g;0@Af_*M*v)lCnkN5FYd04By_j1)qNAXEUl_W*qFS<6EV?-b{UW4n9R&EVoXMI4=fza+%35Z<fy=@9S!`LuSEA+Qj3PM1Q8yc(H1
sTaf)B?`GfYTIc)865+qiSJj6o)QP=bf{zek9m9bcrYtu5cKUaXLJh_OCkY$JS=ArRY}`GX*XaP`1hg`ewt5D-5edwGBF#Vx0_<1HLgeiOHaeK
RahKq)s{7z$bR<ojRM;dCzHIrs~}{^WZbFBme`32k;`jkl}g39*%?aAI#T2Jx7a`x!oJ1uPm&|C(NVcY7npZM#>nDtT##G?_%J|QZ2<gTjZDIi
COV>FEW`yj)ENMbEvWD_1*gKVOZ9qT^CZ8Dzj?)EEXuMC$~j$Qj%WofkoSXwYcF*%8!TccWT%A#$V)z-oIv(;!U?Qdh6@Ee06@3_9)%#_xs9oo
)@BEz=()*GOWz*m2}`F52R`xgU$GV}$>N|afsqK(aHmuHubGwd1ie=BS&zTvk1Lj*LLLUj!?QW+5{uQI=H)q<h?dWoltqCGG?*wM2pO#<(x4ru
2}RWclz$2Q*W$(z=3pdj9+AM217sJK;DXOv3l|jjj7YroB*qtteoqfv2zInPEz7hy9VDj-^TM1d{8P8Cih0MsE1`4EMFlI^F$eB5Y*}1(_9{V>
OX-1z@lyHBANE?mkg1t;y<m4Ih2ZpNn)(ezWj68{guXI2!Q)TaxBYqUdlrkpiPCU-2;*tFO^<VAJ*`VE_c81Yi1}{6yrC6eA6Dhmc02Made8^H
8flZoX2-W_;uRIf+2O2Jp|1}ip|ho#ewqk&#z4eD^h2r_WRJ)IG?hL?;ZltKO!b18AY&^78j?=rI2f@a#y=~S;1%x<U2?$-%_Aib^)>rum+Eb;
=L|*dosG?Qce1Q*c|Q)(oi$6;r^69<=`V&`Smjg)sL7Cv&7;vJ@umUW?5ozpzTl0k=R(TMyaOWm8D1|nRK&!VcDMw}?!<O+&hmhSxJK`<Bru9j
kQm8$)-kN?HXDulT)}xAH8W10Vlu+NyA=1X3X59AKpf2s?Oz+HWP~Gt;REWDeGuz5L7d$8o^0r07sXq2=)}Vo8%3x(+Z0OZF<gl|=zJ;w4y2*;
jy=UPxOrzlrtoMKNw=AD`RP$OJQ!ldyc~tY#{kuh6lq6B(&|kuexVmckKDWYBzt!gD$1|}kTDTaF8-gt|GT{fLsNKD5J8Aw`QcGn=`pqA(gxHb
LT_lSs-97mChvD?xDOQvbXp8B%f06uO%Vp5O~EKyd^r_1f^wyB8$8R6`s|HRnx5-!hG^T3zOQzOpY+haX=T@~Jc2LjX=!bn8EFqs!jp6GI<QLj
0pZ%HUhI&<U*Jx78b2pB;tp1N+~qJbyZd3ftKS|xClek)X&)pC4u7OLIQCrGwc;5@J9{uh7*RSQvI}m`zLJC;%uh1R{`Iyul9j0^+>NZ4Iq9;i
1IlzTTr}j$CmZ<m-PFs~pZJ{uem&seBzA=dI(&(QY~WxOitu}BFjXNE{gpXsKFEVf-qvYFAJY`v#FKVeg=48Os=1RWAR^3S8Lol=#z>&Ma>Vl&
RDyYIBuIM4B3KFEVk+eEFj@_VzM;`I-xlZ?10x1H=Ix-4(U74GGjLj#B_fAdMA}uWSFS*1pkNYj=4MEYx@US%a@5d@E>-Dmuu4yGqO#saLSAyJ
sWVP8Xsd>inc@YZA?Xzh0{(|)^46zQCH>Sfc-gozKA;$x_$x%>$SSnOD_N8#(v^CFoRzIH6g<hAt4c7bX4N3`SomYTssdh3aG>}e`~ZORjgN}?
kKm#v1YEAIRzef+B?oEGN{~A*nGb9vsu@a*84ML*+GC&ROdofI9+u+2q|IVV2LDjhVKIeZ3r(UI0vCFhHJOIWhL*&oV!%S2O!OK!f{Q4AO?<}%
%;Gfx1pU;$y!_*vpOQPwFDaD5Ynwy3Ko_>(lVdu?q#$Q?jIw|}e_vxH3UMNOjkkNV);PTQzrTEq`vRkpm(6e35&q3jqt~!`RHO2KL}4&~&3=Q?
YeFZoq-oabhZpa8{^QzhJbH~7XH^VEAX0WCY}HDpiPp0=3I0XyzhKhQ6sAub%~4Otf6*5Pk9r$d(BdLxPM}`N`{YQ(PvZar>-l`r4LzCjJ3Ctv
;U>vTJV_6*i-8q~?gUHE^;XF0X2>?zse6s#={eLI;KkQm>sHpiRk>g-tT|K7Xhv@B^8FMIu$Kv&rl^x$HzQ9AZ4z2Hueu!dy;wR0KeKf+Qv8^m
vbt$;VBJTY#oAF<na{2&8|@ifHFhYsmzj=9McpjqsD9z5sAe^|PCwmruVP*DblO+<akzpiEe}R%vQ>M7@aM7-bc$=;edHyt4t6Jbt?foCk8o4&
r5VRXC9SNRAO;1miEF2v7@kOK^ea+f(#iA%o15onw1u9qoxJaZ!Ra+cfy1-Dl9>XbATeg-H|0I%$Z@D%-K*AIXCybYXW5;OdKr=g>HVg&RGwC|
QmE;CW@f%7d73?Ql?`og;d6?c7fN1eIp>sRETk&TK9q?g6iCqa=W&u1Qi07;?3X7jWVZ)(jk4txr6HsO#buPuqmaCCZ{hO)Bu3(EjM8)YTaGgD
FBr_IiE$5pjj@^{KiEv9WBhQ?oNv4!F^VlIgn&UH&rFiYQTYR$F;Rsg#+2m0vJE=iR4z`5kzKFI-=bbvn#DI4%hAIwx3jIlh9#$bdC(uTWY&W2
nR}(o^sy9GEar$c##SBYJJlqbQ}j+D@trua+qda&t5;FY8jeeSxo}x88PigV2}6}IG&tFfli$Y8ZDZ{EFowu`IRglD*vML2@Xc8gmhpHkHpQ^U
s0w_G@UnE~8Zv>&yWZy1vyCuC7fhvzV_QWrp2FMVhDL9*?b)uhi`sm;z4_$9)@J+Vi!HK^!ZGsZ-Mh**YB3pQHOvgL*iR?v5Rc8>)5cxfbn3~o
N1I#ZLJ3&j>7O08v%|c;w935Ok^BvVwL3}YIF)Bs&jz{bhBpq|KHITu)bs4ajfbCXwzokNe@cFw%OF`S->cWrJX;&M@s^2CG<(Ex5`ue+jiu-q
sAK+qbdshZ+)i^VVCCUBO{0zHk0Z7|@Lu4{6vIJ79h6bTP^XueAU{1F?vS;|#t6m_=2Hd;$G`9q+H0^5dD?d@(nppds;HZ*^bw_{9@+N5$-cEz
Ujmpk7ME5r6nGzH_azDV?Ku6hFL=z7m!<ZmEhaS){Y8A9@%_fvH?BY#6wsCk|3fSi7oaut2a&U>Me8=His~Bqb7|jB3qQklUcKnEH9%R2Au(+n
M2y?k48lfnu9F*Y2kde-nRZi_07)K%%|0^U@WB8M93Wp$gdS_Z+Dm;2lcQ-T{Z;UMu-hp46AfpM$LZiW#or}57T_S@-)t%Y|FrQfwZ}BS{9T=)
wlX7Mu{|Va`Q?Xg|7?m=ZuK{p<sbf!!H1}5833Xn@%o}7LWY8{d@j#zS2Xpr?w_+{jD8%@-!r6!Pmmf~>BkXkjI|$cmFOj0lfN*#iqJ=KgXgLO
acBKh+b7u02V+Tef6DQ&#3WzZia|aFAaZS-eDq@52J2zsRNf@^3oaBqKb;JET+9exToXNciPD1Imt6xBCPM5f66g@sj(~H`LJBhL6x-cR1PmBe
oTgiq5lSrmPOq>4m?2ZpE7v%l;4^Z4KiGR$$z-w&3iT6xsDAEt_e+K~74Q+$F#@(%iwT}zS^Wnhpjqb#Xrk>~-6ai)-kVp_Ka*?<kcS7#BF|On
gkMHorpGSf8}j4LXAgmH7I+G_YJfvj!c>?@-fgJra0|5kfdndINNpQk+ksk)aY*n^b|e0jckf)W4>7?JilpO|AE2`VrCt(tk>tG!dS9rx*y#7A
!(mJkJH<N6?9(yF$u1<zkPt8yED9H)DYHXU&SQdY?UAO!=xUs>(uV`!ppZFb>$L{mU&-KTnjFa;kq-0?(NE;wAvckQi|g2LGydc=Nx0Mr5JMFS
MTLXoikM8pzJXEf4OKAr@qVSkNoII5p83+;M&ag`_*fx(_=aEr2d%-)u>SUP{47P1q`G|Z<P0LXg@`T3X>WvP21G%$&r=led2&Ox+{LU27&lD?
Zz+Um$1Ifk$2gtg_CrCv@sW)!cs?TRs@+FSddPp*FOYdBBQ?XqQwXmp>2}d<a6tJ}Fo1>PXhmTNeJi81D=3G>v+XT>y7ln}jvcSmYin!w)~nIt
+H&pw+6w2q`}D6q`cxI)TVB7<#cON#*SUD}vlqH}9eu4A*H&tcd-vCr78>e2d+~_tG-~T>E5K7P-e0S&*VmT0izkmhQ^jld@7?F(wbi91tBX&b
y`(xz>$Q6;t1D1veYLivXYqLB6IHx^e?^LyR~jo;7uz2_qdLoLwR=mAWvJ6wTB<Ftt;<5UHvWdomuu@QjeA($xL;eT-(R&ldGeTnwX|AWTVF+B
-LKb{?ypH78#`O7k9#ZiH7s7Ktt_qC(0KF_FL!yVc7L4!y1rJcuhaz^k2bb+@yc2Qi|^I$uQu-6OWBkyTdS?C)|b>$>i6$UADd6Pk9BBy5Bq4;
S8DgxmhE{wc(%=*K+AipxZX9uzxw(;?&J9<8XPOjv}ujTQmx)-NcqM~ZoXWvHP%;Fc^UWat*@IQHb34Xw2oIBwblA6`O?={S9zgOxTOkL*3cn+
u@0+Q;nJ;-o`1}<TgN#8B$sNdD{Jej@BtUzudUx(U%|o^XR|jy*?7X86IftzE44L1Uv9p$@lfGxW9dGC2VlLvzS@w|kDe%WTw23PFWm=hY^b&m
^l4eA(*mXU8!PwB*gt%*p{vyIW9}+|S#9<H3Ip!Nr_cF7Ew9!ZfJ0CWU92zPUy|bO#|lkX?&01xmhQpo>T6W|(Z<6aDqci1U29<T`!%T7uqN>G
<x90St84eMN*!@}jTiXCmk&Qxhh?p?jw96X0lGGLgdcwVF++Z7xwgE%w1U%Lt}U$#Zf$<_3AesiuPry$p!L!UY{K%g8UF{Ld?KfjfM4ex)*E<`
p!nJ5UomzrH2@{oVQ&CU8>{!E^!cZ}IoNIe9!&n;8qkwEkN(+{Pi5}4wH3tKMjePo-A1|}Jl>Kj_h8HGPzO%v{rl^JSDQ~Bsm%d^-~nE)t=?Ob
y?HJ;*;oODMYL%wVVH;Y6)Jx6<O!dN#yXsddq_go0X^4j;BP&CBFME0^pb|JtpSoz2QOcK#%F(ZwYIvBn+LnRbg!{0rJI|obbW2<9+j>%1aCGU
J$j;$etC8IK0+1gr8V}G=Q~W|a8eDVf@|xw<@?Lr{SUYQnwP$O55`2Q&{%>!TwCGAZ9n*!Df!|Oo_Hb%D}Z@x%YruB&!u^z)>v6tX4u@X-?w)D
haYeMQ0+XNwq@S=`wc<f&$hRjW;B4}AeAP(T$km)c)0Ui(boFf+8PhAw7kSyzqR$?V?`K&3PJ1T71-B%7D;>YS35iEXsxawU1$Jmt*xzd4-Y^8
oM*QJ)R_iA_}p7s5zK!6*@mJSjeDy|a^Q^LlT-8bho3RlE&^RxUP8ogz)g3*zG|;uVLqI^wfnqBE48J%Z2u2GdC0f{GY5jQCg52S<o@CI|6ASH
KeurliT*2VN%8KQz!Cr@MFs_`C<%&rN0Ew1CGn9w)&f|7Yk~lTUGO6yt8DA?RY}E(FYl7dd$HqtuipJCe<+q6*{-_x50L*t{*u=pGqW>`1wh(K
uFmBWv9q%?Jv}`=-90_sVqwf7!>1mKKpw?w{CaJ%`cGo%L%*dGvgB(wylZpUw5?%n@pe^Jx_0eVQRynIFG2semlbz|%@|oHOd*Zo1n-J2t}m^w
Y_BZdr<<TkN@)9-F0>K)EbFq+K<CpoCSVk$w9!*(R^d*!Ruk49-p|R#6E+TfSxS<C8cXD3+Gx<u@%{&fD+&4?QXx1fh}_cIx`YX$S^*{~&8kRy
yD&pFK!lRs6mpN^(bJ`|?>?$Ne4XX9&QYB!tpo?w>mUM(p!|L(ui)YeYXIuKq)3327a(z+Wq@%}7RcWCidqGuiBoT+c<h9AztxpU8$_|pbd~CP
q#H)4zZc3IZ0)u$iv1WgnAjKXfTSGDd<l)9voF03YTcwWMwQ6Q;P=CbV(#5vU0HukK>UW^0irk(s!&ktCr^7a2MHdN^ux9+6|dhIbOQOSEz0~s
YY@c}z+OxS3_(uyxT_vI-F@v<BdCifx=2b0-F{f5Td}BI_do%0;O#$;x#i|~Gj6^Me>eR654YgAv$@$A7IUQ&@$>45dxcH-OLrDmvzk62qj`&5
Vm3EPqu&WJfa=jKDH^jI|Gc>wZEkK}vfZs$Zp}Iyi}`=r!iG0DYuxn1#g*?=v)Xp@w*ZJ4s2RPok>A`LlnTYUEqv17KzX51E8L>;jeB>tD8mJ`
w1kZ>uYP}8(-{rGuWp~7YeBnva7_0Wj)BY~qw&|4zVq5QYMth#f9%&_T95ZY<uRIHTUz<fa`l`YWDY;cbedcur5H1O^S4Zj85u#Kz>HVh9D6sC
ozjqQhP)s)8s1*F6YpSj$E}n6u;HPn6aGC4{QilakVCsTW?ubG9Sda{V4xO3FTw%Xufu=&`}gyA@7k_zL&00faw&MApVoJ%uhhjfVc^^oo`dL6
=#*S(o#BB^%E&0g2a8W}lamprWZ6~MEf=mfP9&bZ5O8qlB)z$Kb);M<VHN$uIs6bxb<Abl-Qr|pj43&ZCgN0BC$4Xpchdpp32kDTdu)<(;?b)h
dzqHT6fQ;*@h0OKch~G245m%-hn-l>u)Jqv+MU_-Lbuc?!m_s8kFla^);MT!{J_Z{ar}_A>uDy@k1V=m6D9)~*5(U(cyGBMkpHIxD}mX+g+nFp
bH`0DF}xIkcp5>gW)cy_Im>*SwEh4M7}l+|BM$%OIgU~d*?+{>M##P!04NR5y3OSnrY7vje2WJ=-8Np2YV|Q$dq%2Yf_uW!BT8k)t_T%ANf!2A
_Se!Dn9wOK+GI6)gI+J88tOza_;dG?(LQ%Pu@|`kev@v@qLMzcxvW0b-ZH(@eRUwA^*934eh&X1H_ps;vEADVox_o==jM_CH9pByj@Cvm=r^51
YnC6P$Nd--;)3gHOJKy|-#-lGeQ~w|=4e5u2p{P>T^5C{J%1dC!oup1^b<7Lv`Woj4wyD)B2-Ie%e8zEHhoOuidVYR$MR8*eHFjs527eU`QNaC
W~~$+*vMRH*`{NEB*ZiwAEm#f*%Fzlp>Z06jFLu1ahfa=SYRG-Qu5Xz1`i_yxdt<)h6>zJJBfp?w}Zv`NzE|iGujOYhA__^m}JG3Igl9*Y}Ee-
?=`fINMUPK5+z489HX~v`Av+5;EOx(2tCeLjuVV)!NU$fRWWVo90TkC&j~;p?ob|q$STePCOT2r2srLCcVtI~>z-+MH`1b7oge_}nv@;&YsKNp
rJ`|NECd(TiypWAHo|(O!es>r$bV&ouD?rQuFP0iiIn}<h)i{V@dw-0?^RdU*R~&2A8tQ<v;tMH7DN!Lwd(r%a`nGW3@ToJGH%J=E@a6CLl#}o
LmZvHQPNb-q`_fOA8@{BpnBnL?0N?<#y~uI(#sg#aO9-BUKek6Zr6@vtq_!^AgVhq2(RdK=3FmeWLnpY02Gku9M^*##WBK5cJP>SoLe1jc3jF`
j6{0cN_$jL_S}%-0a1XJ^JM1281zO04rstL7#j)Y!_ibif~*o!DqkSQmL9~NJW2ZXbAQeh0$<2T256XZM?;JlmDp&;w<vLl>=vD992DQ$A(<TG
$8V(FL$a|aFVC`{2>zsw>6A7OJY+YCgE3tTU#KvRU&wjo>!Vr_neIg5sPHSU;ZA~Rp_~M6M&udM&UQKijVL!`w@S)Rd2s*zWAW$<!x%OUm4rKr
*CcTybVzrjJj%MqdHtvWR)&2hH*WgJ#L37euIaJ(CWaBp2+}taOKozeQ=Rw>8kKR6G6VW$Q1cY`y$n}A8M%)oKX&6Cjo2q6Qr0H`s{(qFConfL
`KHQb&oU7OmoBpDdwST(bbA{Yt|=ADhznEE4kw^Vg<KdLEU7&C68&H6CcDw5ym~(Q+WO>1q`H(2<%FZ^P4Ndj{|xFZi~_-UuiiLEqjKUmMz3(<
<QFHmKxrC#oY$vN`sUpg#*><4@U-Cq2b{!npe5N6o3dcfRF|tJOgZ{uopVC;i)|`J%F(ooZRej#80m&CXHb&U3DwhrkC877_r>Y_gvI1BtYp#^
CRPVBZZL@#=?hE~<YVJT(<`qKXjAUw5Y&=?YS(NsZpp~dbV5CE_|Z<S>-QV8s7JTap>me2<laua*9Kkv=1X^1@2tQ6plV^k!e-|t{<Y8}u>zAb
*t|q#u;Jt1y&xv7xep-0>qqPN@;A5!y+P#*iuc3d02MZn){qK-NmekMR3qN0Gy;sboTmq5zhNBu?L5lhL8XYIh5R<(4C4w#=HvFs47>1Pb@}!C
fcEM`YjNr3EEmGtC_bVe<$kvt5A*q2t9-doD>RE&=kxhG48MH2I9K#bC3tLyK>3$T#nSas10Km3dO5frG@5hpxCiP6)V@)B_3EnuJa>1?m*<+b
SFaV|q2|M@=8bE`tFOWn`XrVwH%hO*O6~gfdinCT8~*iX6Sk9AhPCctJ_>(`f>w>Rkvx>Zn_9PVG=!xJns~V|U-Rp`e7aZO2hu{&-T8XA4KgG@
lihH>33$vm{k^b#RL;Z1wu5|h1X9*s?lz2P_r70WqsMztFNZsDs~cF4mVjO&zZ2!r5xhCy^Bd$PT<gYhcdracuRGr^^$x8WE9mSyxT)lQ5WMrS
!v(RZ=3+(^FYfk+;&cA4IQ~1R>$+C)I#j?~^J?_eYY~cJ#fJ@x$A{D5&No63@ImTswu8g@HwIB0Hjnaxc*;@F2b!q`@j(!D=KVIPTY0{}i|)cf
9|5fIguNkQ32+{ii_nc6Z+Q;7ypaHcp}q%EnMxAuUoJLF{@ir~_e2b?Y~Jhc4)wR)UH61v09_bw;90&xA~D`!0X2Eh_Y<5VqOh>l4;w>?41Ac!
fAVti0!rG0y-rl-jABkHw-<IeURtr)cis7x-zygj+!oUPaD=|F)D@^0GZ`kHu(|m(oY;!BGpFd-Dp)Yz^Qj3K#pOJba~?GIPJ~RbOh(7L9|iMm
U~<qY&NX)A6|M$*+}=SDwszw3wL$@V-uK(uJeLZxS5XVp`V%i2)P~bRVc3ye%VJc$ZZtZ>ouHL5xzxrmn^-`(|6AZ)0xTDjm}bm`={?rRdll+p
i}@YKNzt3Tmiibc>j1jT*I?c5mg(O-7N{1Hp${*xERphVm?Tij#yd8aN9r%*KhWV$DGhyU-UaYw;wc4M%bA$(`1?bd7P;IE4}%7fRWk-Q+oz_0
-SY4YCd0vPrrGWu<PXbuLCatZg#dRBIX6fw*^`%It`it418UU<@YES10OcZ#ih4fS0mep)ASi?A0Qk{?>3|R+NvM#8T175bk@*%!ro-sk>zbU2
cN%S=rPM%Shci}9zDO;K*8F-rH2LZEW>8Cmd%4+cW-wv}I3hP8frKJRVgQ;id`pMmMhXD09~dm}a_xF)u5|T8tI_KFM@AKv1fZF)(;LJ?ts{dB
Selr)e#as+YoG;ljMr%-6wyYlx>~zi-#y2IlB=UYtK%xOg__?ViuHdzd#5vjn@boBViv!V%c8s!HX1?a1lzR26nK)yq!5-+3;=T(<l3;4UYfKh
#)&{b%#)Z3?W(0p)IYlWkMJc?EHPbTgfI-22SV7;Af`i>M$2>81w#$`{Sk(*&q4}QIIFM=D`tB`;=j=f#z`c&vc5eckz~&kfwb3)kA~y6Q^Lu}
uy08D%Uns&+|5}jFW;P%l08bL__q=6TVbPu9(pZ|va~=Y^|l{H6?EY{ByrrbZtfH<YNdh~m5l9JlL??dsGpMBcZ%GC-Y^XZ^o7wTb#%*}?>aSm
`Yr~-IQ``G`Ptj2&nOhe>E{?j!-6u3hjI1<)7e|j;$4g?x4!z1)fM;VEcD9&(1PdD#ux$;kL9rQ9>9cqA(S9fM!ztSPVh~)*@QxJ6WQsuVd^+;
hv-+LhPjOz8*m-?sN1Qx!}=~fH@eG+TTmlu3}2pphLJmN&hlrYxB+@ZBfOfFDn2jBaqwUHBxX>43iOFpqqyJgw9@k+N^in$lK_iCtLzOA-|o=!
!h^*J)ras2R84x;d%~?sjz8j~Qf_2Fk8A|hIs#g}%d99)awv?3#XM)q7m}l#`vc)SdEV;c%=*05WhUeE*5~+CS#=eTVY@bn3Xfd#`$&okt7;C=
p?2Z)z0(gd@XOhoCPk&c*O9$&`T;DKH&379LOT8U^m&>b(;sVir*BW6!czQv+E)ts3#Y%Ma5VrVEZ%pf04nDIdIHEWvdz=eKcD@4@>j`JEZ_o7
V&t6tV)BPPCkv;41jybx{amYjbCxFq?F|%~8-Bx{6UEl@;_d44S_QPB!)=M0ZQ@=V_UZqUK>%sUjHss=hUaM#nCJ7eCpqhiohxqTu#I*%inj3r
GUX&Q8+mg2;n~lb*G+CjSObGYfN0P+TRHv6q6mW+B<MvFLhzaXJvn`h{XF>wo&W?Sn=kdx>)n1oXj6=)v2DBspS}ac`V?CF0!H;CEt=ukk7R4)
^|KA6(<8)SD<2R7zOwLJi-!Nj*)L>$P)BwrfA9ru8yH^kmpaIezJJibgd7H(9BdI|Kz@R7$q$0VFy4;+-2gqIn((_<kMYC*12hUB0`+jDrl&}9
+{$yDI*RGYj~2I#i!Nt<3tBA{M7s)h+3Ifz97K-UqJ<kABLG*eYUX4fgvlVbU=j4u{$@*dVdu~q*{^g4?KaeD4m!+{@N7JChr*P&7WeVCZB(Ip
w`{u{xynCscH`xn3!9hht=U$tURiL4_RDtJe%asa&D%NqCjM^6_;Ue&w&*8Rhu@C}U3`Lv%}eljdG6JD`(&fOMK&e{${xshM^48bb}B0ablh?}
$HxVCUclybZWeCYd1%jeXY4EX%zgAz!$gQ3*NeONP_}eRMvL_}zLbOOEWr0bk#?Dz0tKHM)4#xL=7^8Df22MO4lImJ2*uD1xiAC*Pj-KhfB4AG
VI0x2UCKAYRv6nka@y9OF_47*nj+RE1t;!FoxG_71*&bI=ulBWMMu4*2s3NIQvDVMgu#HVj_o%vWh_;--Q#0uLTe$~=^n83u@|-6VWV3g>;Zk?
*VT4_KW`r`H5{7+4cqld9`l3*Ua?VGwdW^)1>y;Oh=S=IVf=-z(r_plXviEiu8eIIMgr~8ZEO$Fz2~^|Vbggjc8AGe?6I<-E$QaOz*dxntsH1<
7sUuFB{p<{w=^6iAwEV|1ND2M(*pv{b$b9Y?l?T)ZUqXCkB2AoT~8jTuhuXqoCljZY<aM(evn^8=<*a4-7bsS&)EX6d2|>8%0+W<$dOrR@kGQv
$*DH62X{W{wqMa=?>qJ^fJbKp_6!5bbpgM9kB^iqmCDsZ@%UJKzE+rXhXywL!5;9J4Dy>#rpRpImVNpM-n%f89mlhKMvR$QG)yGy36>_e!#LrK
XQC=>78oK=pXGQ5%~rTb$pZrb8N@p_r}IX7>3iK>02`B%R&0A77j~l}JdOI|JlypfK@7W1vJOwu%{GpYf!f|X`zdmB+R5!1IW(7hlkq!5qw{qA
D_Ma(*q5DNH^j_9LkS%}A0P8yuN`z+@y^YXEBSySYe$0`N+|zI65GGveuLY<m#~$7g!B(P$~#=}76vEgh<_l;0J323K`{+C+8^V06cZ3+fe$I1
@KcsLZH->`D*~cDzvuKS3q3D*Jivq~xxG$>7%zsP_B?MNN)APde<(`&t%|dEnBVIFA1dY!Ds!bmZl`jipmorw>{Hv$Q7&|0GYMy%eKGue(S7A0
Vd+KS_BngT*~wqcLv?I*w%>AJfr1;ZUd{F1=ps+BY^G*~!)U)n=S#P{hk!-YPwkn58K^h2GXp!4#Ya?|m(VbPVmT@F@O-0yN?$*~Y@xwo)PqI(
5SLp8&qndC*}_e9@IWJw)ePHhRgSJ=un^!`91N+VyzHxlO%saY!JcU#AhW0n?6(%OCjGs$w*g+>A^`&cJu16N(IFHi)2I_(&F@o&j2!vDNygi&
&?9V#YBn)}yPC*C4!@bDO0Q5dceJKvQ6;pGm<W{)&t?_iENX5F0Nl4o4Ge`AX^(Qu{Z%2VI6A-F=;ngQTY`H%Ajh46JoYw_!`ib-zHxJ0z;tT6
TRQvOt#rLzm?30~xd<NUxRjpSb$D!JKrYGw%QfOk<YA&f;bKVq8e1E?OGuSDwF7p^krgKEKR>mWm%dkp`GU^E{eW6SrbJ!H9bh*&ikv8RX=QXO
3nrq0A*JmyXsjniAN6y428Fo}5dtghqBx2-I$Iv+IR;pau%G~#kfdbvZLE6`cA{DRGa><)MB*>NHek!uJ5d1HGbnTMm%UEgMY3LyM5-4XHU&Ww
asj8;uRdZt7Q-g7!i@O}Pg)QeJ97)CzlVL~D-sGoXS_KJMMl+qyu_>E>Uu)wVHPJBQr0pgofqWsWHEL<ahknd2Lgm<lJ9v`Qy~3-;=X<;)w1cZ
)?wSeU?1<BO30^DsenBLl&{P#EuP6PI%Kv%qit-DOy|hE3xNdm_mq^HU!MI8{(WaM6obwrI7Z%H6girnH+=%6x;T+g{wGH8MFP|ag_tRBsfo&Y
L0I2~R==PK!JnPIJswgg^4JxN4GGb$2v_trGBa4iAX5G1&EMD)!T)VSBCyNo9HVTFwvTGs1qWhSMaIyefpuw2__|ovzDK4<eC$)Git^BB#Fz1c
oigJ@YCE054K(RLm(}9=2CYm>*_7_=dLaMcH72Q>qOvM!U4IKq<KIu;JAEIjtp4NViTn-QNHlz~S%ue$HLG6a)wmM7%a}<u9(GD8ZcC^|;}DYR
3${?ekV^|$c!AA{<l^A5o7M39M0}==62#pX)E?3y?w+7yns#$MG)WOL8<~uF*k6$n@l*uHmRnH96cQ$tbfcXB;VBFD^S%_hiG?FMNhzBaOS|s*
@h!3}&`&{u%H)NTxIF`}gjXnty9lZ>c_tNvNt7#y<%46Pmvp2=?{o%FG9tX?^$N<=v$LO_{aVwwNU=Km>DjMQn@Wft2u1jDzx=ZLiQ~vrN#3W>
<G6)A#UayJ^{?cR-@>hqz><qj)?uGo9@%Ix^B0Imtwklixt>aQ#!M)e#%uDChF%)^SF{|_2Ki+czO~*kruDe~WopS=g01jY3#~jS_VPAobHPr^
W~11I`kIVdS_kPE<oYC}-wCxz06^3%$>R$m#OK&E%7zo#V96^7x|7QWwoyW0Kkr+U7RQKd2}tU+%CYx<SX*7eTRUN=6*iC3*mRLb=zO=LqlrpL
SDV-bf#xP);~2`*Np)m3e0BDORAwZDr+~y?NWQ>IRa#|vAa@HxXXy!bg%uLDqu9#G@={OCS+<_97#JvhDF&u3dY)<TX05+)`fJqVlh?Qbl97b<
e&EKR)2KfY2M}jJA_P!1jqr2Q=>1b<Wn}93ER}lT?1@EZH-sZkw;PC&^hkF(JcsV`SP{mdCsW>JZ)Jv-qa8c(V9M6bnj*jvR}8Ha;Wtfv)D}`Y
5?7H5Us^%Q+SwVZtbKuxsRg+25<~eDCyP?M?V(riMsZqIJAIdD2C5x;{(g(Iv;p=1<;U-m%?!l8pCDaQ1!3ctl_uz8hoicfEV3MI3V!2>0|<xi
RK+Y~8N9{^e8wV(jYYt6qP7C!^R0jnrta7}@x^~@;xmy;t{yC$0qKN|pi-&Ww;#Q3gM{`z$Y;Ml{onBS_ou%?Bj)=c{=Em{*so6i4GNN(w<ge@
piON2he!th@3%DZk}4`1ISryl@*$I}2Gm-0c^RO(AZ^Ij%C>}rHugi_(B)fwuNdudlmn+*QT$pxOd~hGcWLt6$RIZ%C~5Q-otNHBF(5^A%x&L8
DNmVR&)#9vYtG=ZA2LUNg4|fLS}B-3&tja>-<o!((U|~`<;g>DG!>8FLol!(6E|Zc_@S4Xlqb#Ez9Mx1v@_UXe};Bx;Nl+<Lxcuk8J&aSj+Mii
-xB%B+%{=ihfUaYS<ueUQ38CL&^j9gND}xNbM3NPqv`ZLpn8xhE#%uQ(mp3mFABc}gQ$IjsHJOzty?znyr(k7xS{0@B6|K<`2c*3vVkdVXBa><
o4_QQ8PViR9fjQpMl~I-Bt&te(pwgZ%pVEjz@wfQ7D><y@eADO7w~I!DM?B6yrFC8R_lJWw&VbaxtTF+;CHImF)ZMZaw%)dmat}ta~PB%{{&JL
9#~0Fg)%lq2VYS9j8i>*3OoYDG_os#lsCdwFxBKUu4xtj^5(ymP|SNG9YM6y9z%TfMvruA72m7%!=Rt5k;{Fh#!(h-*2HuuoAgd412=4V%~XR6
Ebok?LH*EdI<ZN+kAQB1Z37X5B=Ulhi&AUOB83YI{|uP;2^Q&OaV`)OSComs5y~b&2keOPJcbn+h)D8zJtMkEATV}d)kY_1Ap#PPZG1n9<kU``
xl~41%1t!-@61%Dvte|GwS+a~H=0{dvUXlDm#`do^8^+KF_0hOCW(vXLm+(U%-|HRXMsHYbJBJ`p@kumtl~0zQ&+8VF&P9;Fz=MIyh^Vnj;cig
G~O#f!2buWq~{DxqDyfZ+O)0|6YrbM?d%zDj&J|v&Hu~xDG3WQ#XZ{I`;`T8{?@EGtz5^gEVMizljv4w#zxl2PjpC=sCqdi=e0DcT|2aC!QW6G
(YSV*8Z#{c)DS~7=454zq#;fowch%8TDXmyw(N4kB9I;hu*v0YWzS1Y6BDhM{JBUuYs+JdEZa(&w(XPDVUmy%dpH>wQbHZ+eLY(FAQ=N4x@(Df
Cz*hF!+jwL=BY_08@51{owIq&_7+jiuA-V&CF*VLZq4&kr?QKpw*2Z=CVtD4@iu>6T1d%~oe?d?Y29+{l<}?Qb!HN~Si<h`jbQKAtYt`^@;b8%
fHMWNQwVbud(6>cdb)w10Yj^S%-=XZ#$Xyk`X7G1>HZHgq>?)Yas&8-bNEx?k_V!THtrX<My=hMJhPznQ1}*TbB4(#K?;Vn9(`|O6nLd#U!<I{
g!fc}`WBx1k(Enrj8@@Wx%9l?x3sMiol^Zz=yVbp$e%$hApuC^w1U48qR*|snD(6C(4gKK*|kijbLbr;+(uU{zBF8N4q3#RcD{U~_PpAlj$7R~
r4O;9=@P=9N78ZL(iXbJnCSQG;q3j?Y68s!BbsGvbaF8sdg(<gOr4+7u}uoyy?%ff%Y%kG`p0EVXUL?s8I}EdJn-A;37U%g(Ep~0{{Zz7mig#}
h^Uu`g(UT*A$lTBe@xEjWd4=MNXE1vNMCDCq>5OVE(AJ}a%T9?Xc92*+Z1aZLcu1PvwtD&;%)0MKYcevRCKn)b<wePhHWTZFk}DcQwb2o6Ft|0
kcv^ZhKk9v4ehjVXs75uZ@alcrSA<QzZK+m;TQVcD7B(#xVf<JJiEF;f!gAtdWBz6-Ym>XxL*Mwfc!usDtjfWySWAyiqJ_(aaz8idv!21dW(gv
8Tb_ahWd2>!lMYPjUb}DinnYl+sH?I=L?almmD>uXwG{QcO~u?(XE1Ano($!oXo@>qt1W>ivyhpJ-n~bIig5g@D*-|6$(Bc?xCK+nTV(n;Sas9
`8hLvj5*;z!_y1mt3RQ=^ZD5?kz7PG4YQdsTWF?Wpes$kl9Kr8XVNkAEq1s6E1YouJFQdFz<GE0Qpz=4M3e9orJHn3JSzsR`c2xPxt4CCRGqy1
@~((BHpWbe%STo*EtPCu)xgcT`eosTQ{(;@E(WJbspsVluuo}o<sm&c?x>*3m(ggSZp)?GjQay_@;w7b&sjKm+rZB+lO8fp+<ynm^D7}{e99LY
=uG?B*dzQb5=^^yl$8cEFdQ*(QK?sQk$a=JP+Zd+BWWZz>7$F-5Y>M2Oq$2e-qE2pye4ob{DZnnV$>6tP_&Bg%3CseHHLJ&vl32)a%RChPh<Tj
nltvai-&lA&D@)Z_~qG;Xpwv&NQ4vv)srBPbCERq#>Pq0?+PdFC*r0`CL>CE7<1VXcar;2OWk$6m_=AzhemMzKu5Sp|L=g3{+y**vK65piI8u<
qS^i&mj+3`z{$$We2-WXKGLjA8xr_OTC#R*>O&grQ?_mhKlNnk8D{^{{gqZSFdF3=PT^hqdk*ra%$3a#Y)MR3+w)t<6#uC4z$vv|VGt#zkM8m5
U40fovvWfbcXqmsvi)FnZQah{#o==5Jbow`Vi}Zu=9>UY7UTYsS3XK%0N{s&Cisn4Vcg_Wh4RJ+bOhdB5TRW05@@{a;_tVEew@5O8D<o%3GHi=
3$To+0{Xvl=cOR>YZPp>+h2r<urKp1P2QO|ct76)fvMT;SABpgR07LxC8U73uoAr8d2AXqba{g*WcK9FN(lrd8slch-uN3ZVj+nAIBRP3S$Q;W
QkX%O5i-K>p18|GXXO=Jg*>t0jqbc`8?53Pn+sr+>l_o(;d#n^8-)I8Q#H)&6EE1OJ5?W_WKO5Xa7Gr2o#sDuKhfZB7TU}|B^QXFuxA>2la1q4
=UE#BP<nBEV<JXz8Ql^8p$nb+ZFy^tDF!nvJX)&^v1<%5U*51yzVrogEnsM*<pAHZb2f$_vbS>4j^F4W;LXCXMoxxI^*i~d*Y-OdSkxP)^VrA4
7fC{Zx-gee6*h@*KM(*R>jR{6|J_}iE+?ku^9>&0Yw=#&!6;(-Dt*H|(pC4CXYCoRI%Cg@uf+o4ql<Iz5F$u{axtK5%!Up54dMJQ9jw$d>MU_u
K}>0bbP^aRzHcl~#&keFdc@D~)M>64!3G;Rh1}c?ccQKskDlJgSswP9s+Z{&Wx7U=_*b0o5WvK1+AH#zabSp&Mhe;D<S@auERe`37Fb=3&V%~M
@KVt69A)A8>S$eTLLDaytL_(gEQcHHSLPwH{WTDt@-!Id)G|gLUsLPB*xDLn7R`h;V!9}^!1ELK{rZr2$e$Rp$sXDbyp_|fqaT3jSlsY1(Jclk
t_?tyjwc!X$<OyKb<*=J5f@&Np!Es*pJn(1gEZ%mT=XUd|9G053mGDxJ8~E(DOg3b;iF7#7GT47gk=H~<Tktnr>@9kCtk-D=FA(BxEHu}e5`)w
?1Yn6qU27bEy^@2)Vb|W6WreBP4k)3XCuyQBYogTLV#FwTd24tI12nOY-PD-oKF<LE+lc;H%4N|01CRpN_KOmxzqG7SJ#O=?ZVFZyGZJm3bRSm
D;x+UX-=y+vBBiJiD+`<GK<!zQTZH*Oc{Dpw-lm`TMD|NQTLa_+Qv1F5pP5NHVI$rkk>>iG6Dd)x0Ln!VXBI>_S)_!5NTiPC~;jsHwwmU>7tuo
C(OyZq6hV<<*`SW5yo5I3f{GISl%L!xfZo#-f+BeRWJ*E?AcL24Dj~;s^ICdN2UXr!g_{|Ph=2u{8}5gJ=FMxi4&TJcY<BrvKwJUb;MiEC=hpB
Eeer9Zf4Hrrmc;4lkW1qq`H7lU3q6o^-AadQY9z#6}Q}XQ$@_ggfVN<kVecFs1%NcZ=8|D*bBc_w~QDe(`WXJ?)IA4U#akWy741<7J%|65If%F
1%`<EH|;SSDJr_x8wTx-?T=*$T{!0##@zsYmz;inAl(ihfaXXU<4{-S9W<?2jfnc^&~mA@Z>)D|5jPAPCLqu_Gct;yAlh=bb7DjiF=&ico6(P%
x0Iz_ew-ly85%VqtO+@N(NFz)FZHzvr%99ys7@0p0wMCit)Wa+^#~X&27Pa-`h8GN<-P2(y4IabrnRg|uQ|1sm6PifIT13dEM3cUGK-XS{>@2m
$g*;s%%MVFrgN$cO;ZA@%myN?h7nFAi5ikf)Ioc^g=Qa6E8OrCzXKV22WX9KG{?tUi7t`9{BqDXO;3(Z48Poj4x>@)15^)z`}SX3zrQTxd_wnz
=wNF)-5X7e@qYXR>S|BOc<^U3--$cJ9|H$^!X6~(%g9n)vV@Y8Bw9-ojB80OQq7`Pt1Q$!$t)eWvcOu6KwVAQ*!Jfy+VWv#;n1T|E(0}rO!1D5
jy8udCpDMnPCuO_v?eX=R~9DHz`pBoFt>`c54e^jkt`2niTKZyXg7YNQN{ag2xkDZ<k$cW-V?TS0U(5?6c0;bI;$A<(RNip9co^6$HAU3+6`8N
buX=Tr2^(Znx|lpGME``7$OSftOy2=QRD%-T3E;1?U%}zHpJuBW`{r9CS5P2aQx!kW~YbYsXLAB=qTF8xH9n0(;J%&I{Ta|PGt6?H5zu4v}RmS
CjO$xo`>;BQZx?=J@Kuo3u1O0Y*XoW0Gk3Q%aR?b3}lvd+3Iv3`(^9i)k4v-05L7Zc0YpN+g6O+95lU-bsH0$p(u)k=Uz1Lno5yIdFMo3Y!ZQr
L867vWaEG)qcbhh*r4BbvQwIxS-ez#_(k%4f6&?93qcSeuDacAHZfQUx2R=;5O@|N8}tJQTB&g7IV%NiCH0JXPyl^?8*`&JqRM)IfGO}oAD88J
w--}>8_sltqABMK!rh~R>46vmN<SpQsKJbMwkcS+Pt4m$AS-K`W79LWZa2Ey@D|nf4!i45A8=B)lKec!*fB_`-w(D)ieIOL*uU<8l3Z`;$?Rm#
C6hjoRK|jEcuGf;wDD_CjGQyHC1}uK<xMAfML=UajzGF>o9c;XF=!U3p>jlFQw=#(G`WqdQ=w%X-EMX;F-=*6KkOn1&KTUd2KNC$1hddZv%mt2
+qhb=mY%y(mX&3uNWTqOY#a$>Hmur_74HO=7JAEajJ4}Yw71(d+=sz_NGTGR?v^d=R}@i_&^uI@qRW-7QlWG`Uo7TJ--ho*M#{eY8j~5)*Ozb)
Il%iT>J6vqsR4D>cecq5B~qmgV#tUPRU}u*pw~jHzz6|dwyKA~5HVk*V1}4x7~`p1gHGHX0Ad=R1-mWCR+OF7NU9lGEldL)cPVz3gfbGzKjR(D
`UyDat}x(k0uYWX8zinbW+qG9WNN`&MnNAoENwdJg(Y(*Sa(++-CnL*4<1(UEUhiAu23(J?pGf!-EoRHa@LK^87n0-CMGa@+HT;-ce)*bEsjJU
rJNP*Aol8*O%a}&0iv_hupV@lLGreOLsS%nVo#aRKm?9k{b238%U&`Mlphh>*`<V$e4vK~Kp`SUE;M#SHRO8M!$F7I!~C!s<0)G~NV#PK08^p{
^8(cwa7>|#3G-lztTn$GV7suktoQ(ivxzK~a0wIX#{`jFAOeq67VU<;9wt_`R;e$!H$|2M<ATkClZ{7l<WhagO)Us3p?#T!G)aXDOeylSC53Je
v7cTprL5(WETju88AUTWYwgY=5K+Y<irMU}J*eK%Q;Si4NK6$;3C3hTV=ZuQ*}{ZG;SU2&Hm<Ju@}nNehD(rUK$^naH(NQ?o{wQ-Ipl+AQfnk>
9mA4AV`g_)sP_pyi0|4kaXz}crF+6pCU+DVU$Mb)>Ib7E);flHZFbvXcRT9%Jy6nO*&aqf;%^mNw`omqp&ra>98%4QL0l$d@-Ps3x>vC{9Nzt5
bMQUf?<0>=x6&q;vj!2KabP*+hR?y$YaeZMT5GG;?Y7fg4aFr)=S6t~NqBOSMB(`82_cG1FV;&H9x$>8SQLPZbcR^*afi|p0*v?zw{vXEP4ZL|
SI<edh-(pPSf*Jl8!01kX<{?pjvsB)hYtPgrgDglX8j5z^MX}?`Mz)rfZ4Kz4~Qj9#)aTe+B50{(IB7_y`++;!b_|y8F~r?R=P0jqv)Cvq(NnO
B+aR;J3b-Wm<*{APbhSv<pUJ0<q+rhD53dChY2kZ`zN%Dwl0#M6~9Y0b>U`!-uyOf#sbw&LJm2yMQ;lsH>dE(!mS!*LWA2x^OdH(c?pvgoB&Oh
hsioPvEAw7hFV;JycOQUoiw)vC8S9fa(X*duTOGAdJkH}C4Id~L43Moq4!QxhYAmd>K|bKc+h9-v~8rCzsF9T<0O(fEf}~k`RP)LVp^!fS-!H2
3c8*LF)MsL0QEnLtXe>+{w#+t#pE~?a87-bDY49%5=&{K#8Rcy=@Nw9Am{;0009P2X6=W4^y{}2#A%rX2Y~Xh`o7!5=df>4$~n+@AH8nTUI4NK
EMU7GwCD!2rwKZQ*?B8$1hAK*6Oct2bfoBkr}@;05LTqbLDUJNP9ia!Uoe;(D;Sh6C>Ts8Zd~~~d;fYI9h#5{u{SR*E@K{t^+l9q6G~dVd)K<N
y8P(=inVmlT3KDUsy|p-TVG3N=6j0|@4UA7(7ArqrS~h3mY1!&)q9JNme<w1sC><OmkOrMOOGDhU0m1u?OAKp^`w&u00HZ9?M~Hk)~d_ZJL^`Q
B<jBRaP>Y@0|=1T_g||%tio%xRzlnjdmj8*T)Atprwqopz=#@{4O)X^_2FGW!fl`}31(v(_~BjX*;-z@zqD=@VI3=K6MglxoZ;G#xncL*xW4;v
^#P1?1(S|1t*j%$1+oW^la(*xC(wGGhSs~Q)|D&P?do@y($gogSY+h&TH9ol?)#u(iBX|4j?@H08rQ#KLx76)*QzTiY)&F6HOi@NTaQ+jzWb;u
SrtsD;8yfYF|2v33bVU(kN;k|G70~89#)aumR9aoe~>~<m>hsa2?(ImB?E90CVA;xo5A00wO*Wp)DSaC=@K=l&@>4}+22nDQ*xCQN1>Lq9gyw9
u+e#Y{%%+8c2|bdp>t%bx-uN}6azldHmxf|lQ$ounQhO{VI^ZLyD}8!7R<YPGJPi)t5aSX@+(gDEPhfFWNh#xwTE08_JdyE(V%xvM)wm@%P7Wr
>D@)tGm5D_eZP^7sWSIu`u2keZZW?NRV_6xvZ`D<InT=A2}zpLp3;q7I{E)(S@vr
"""


def _unpack(root: Path) -> int:
    files = json.loads(zlib.decompress(base64.b85decode("".join(_PAYLOAD.split()))).decode("utf-8"))
    backup = root / ".polymaster_backup"
    written = 0
    for rel, text in files.items():
        target = root / rel
        if target.exists():
            try:
                if target.read_text(encoding="utf-8") == text:
                    continue
            except Exception:
                pass
            (backup / rel).parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(target, backup / rel)
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(text, encoding="utf-8")
        written += 1
    importlib.invalidate_caches()
    return written


def _safe_app(error_text: str):
    from fastapi import FastAPI, Request
    from fastapi.responses import HTMLResponse

    safe = FastAPI(title="POLYMASTER AI (safe mode)")

    @safe.get("/api/health")
    async def health() -> dict:
        return {"status": "safe_mode", "build": BUILD}

    @safe.get("/", response_class=HTMLResponse)
    async def home(request: Request) -> str:
        token = os.environ.get("ADMIN_TOKEN", "")
        shown = token and request.query_params.get("token") == token
        body = "<pre style='white-space:pre-wrap'>" + html.escape(error_text) + "</pre>" if shown else "Откройте ссылку с ?token=ВАШ_ADMIN_TOKEN, чтобы увидеть ошибку."
        return "<body style='background:#0b0f14;color:#e6edf3;font-family:sans-serif;padding:16px'><h2>POLYMASTER AI: безопасный режим</h2><p>Сборка " + BUILD + ". Код не запустился.</p>" + body + "</body>"

    return safe


def _boot():
    root = Path(__file__).resolve().parents[1]
    try:
        count = _unpack(root)
        print(f"POLYMASTER loader build {BUILD}: {count} files updated", flush=True)
    except Exception:
        print("POLYMASTER loader: unpack failed\n" + traceback.format_exc(), flush=True)
    try:
        from app.main_core import app as real_app
        return real_app
    except Exception:
        error_text = traceback.format_exc()
        print("POLYMASTER loader: application failed to import, safe mode\n" + error_text, flush=True)
        return _safe_app(error_text)


if os.environ.get("POLYMASTER_SKIP_BOOT") != "1":
    app = _boot()
