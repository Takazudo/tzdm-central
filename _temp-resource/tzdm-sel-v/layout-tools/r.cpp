// negotiated-congestion router. grid 0.1 mm.
#include <bits/stdc++.h>
using namespace std; typedef double D; typedef float Fl;
const D G=0.1; int W,H,NL; D X0,Y0,X1,Y1; const D CL=0.2, VR=0.3;
struct Sh{int net,mask,kind;D a,b,c,d;bool smd;}; // kind0 rect, 1 circle(a,b,diam c)
D dist(const Sh&s,D x,D y){if(s.kind==0){D dx=max(max(s.a-x,x-s.c),0.),dy=max(max(s.b-y,y-s.d),0.);return hypot(dx,dy);}return max(0.,hypot(x-s.a,y-s.b)-s.c/2);}
struct Net{int id;D w;int wc;vector<array<D,3>>pins;vector<int>pshape;bool stub;string name;vector<vector<int>>paths;set<int>vias;vector<pair<int*,int>>dummy;vector<int>occ[3];Fl lc[4];int noisy;};
int main(int argc,char**argv){int iters=atoi(argv[1]);cin>>X0>>Y0>>X1>>Y1>>NL;W=int(X1/G)+2;H=int(Y1/G)+2;int A=W*H;vector<Sh>S;int ns;cin>>ns;S.resize(ns);for(auto&s:S){int m;cin>>s.net>>s.mask>>s.kind>>s.a>>s.b>>s.c>>s.d>>m;s.smd=m;}
 int nn;cin>>nn;vector<Net>N(nn);D cw[2]={.2,.4};for(auto&n:N){int k,st;cin>>n.name>>n.id>>n.w>>k>>st>>n.noisy;for(int l=0;l<NL;l++)cin>>n.lc[l];n.stub=st;n.wc=n.w>0.3;for(int i=0;i<k;i++){int s;cin>>s;n.pshape.push_back(s);}}
 int nq;cin>>nq;vector<array<D,5>>Q(nq);for(auto&q:Q)for(auto&v:q)cin>>v; // x0 y0 x1 y1 penalty for noisy nets
 // static owner maps: hard[class][layer][cell] = -1 free, -2 multiple/blocked, else net id owning (only it may enter)
 const int FREE=-1,BL=-2;vector<vector<int>>own(3*NL,vector<int>(A,FREE));
 auto mark=[&](vector<int>&v,int c,int net){if(v[c]==FREE)v[c]=net;else if(v[c]!=net)v[c]=BL;};
 for(int c=0;c<3;c++)for(int l=0;l<NL;l++){auto&v=own[c*NL+l];D r=c<2?cw[c]/2:VR;for(int j=0;j<H;j++)for(int i=0;i<W;i++){D x=i*G,y=j*G;D e=min(min(x-X0,X1-x),min(y-Y0,Y1-y));if(e<0.35+r-1e-6)v[j*W+i]=BL;}
  for(auto&s:S){bool th=s.mask==(1<<NL)-1;if(!(s.mask>>l&1)&&c<2)continue;D g=r+CL+(c==2&&0?0:0);D x0,y0,x1,y1;if(s.kind==0){x0=s.a;y0=s.b;x1=s.c;y1=s.d;}else{x0=s.a-s.c/2;x1=s.a+s.c/2;y0=s.b-s.c/2;y1=s.b+s.c/2;}
   if(c==2&&!(s.mask>>l&1))continue;(void)th;
   for(int j=max(0,(int)floor((y0-g)/G));j<=min(H-1,(int)ceil((y1+g)/G));j++)for(int i=max(0,(int)floor((x0-g)/G));i<=min(W-1,(int)ceil((x1+g)/G));i++){D d=dist(s,i*G,j*G);if(d<g-1e-6)mark(v,j*W+i,s.net);if(c==2&&d<(s.smd?0.40:0.45))v[j*W+i]=BL;}}}
 vector<Fl>qp(A,0),qa(A,0);for(auto&q:Q)for(int j=max(0,(int)(q[1]/G));j<=min(H-1,(int)(q[3]/G));j++)for(int i=max(0,(int)(q[0]/G));i<=min(W-1,(int)(q[2]/G));i++)if(q[4]<0)qa[j*W+i]=max(qa[j*W+i],(Fl)-q[4]);else qp[j*W+i]=max(qp[j*W+i],(Fl)q[4]);
 vector<vector<short>>occ(3*NL,vector<short>(A,0));vector<vector<Fl>>hist(3*NL,vector<Fl>(A,0));
 auto disk=[&](D r){vector<int>o;int k=ceil(r/G);for(int b=-k;b<=k;b++)for(int a=-k;a<=k;a++)if(hypot(a*G,b*G)<r-1e-6)o.push_back(b*W+a);return o;};
 vector<int>dk[3][3];D rr[3]={.1,.2,VR};for(int a=0;a<3;a++)for(int b=0;b<3;b++)dk[a][b]=disk(rr[a]+rr[b]+CL);
 vector<int>stamp(3*NL*A,0);int st=0;vector<vector<int>>cells(nn);vector<vector<int>>mine(nn);// occupied (class*NL+l)*A+cell
 auto addocc=[&](int n,int sgn){for(int k:cells[n])occ[k/A][k%A]+=sgn;};
 auto build=[&](int n){cells[n].clear();st++;auto put=[&](int from,int l,int c){for(int q=0;q<3;q++)for(int o:dk[from][q]){int k=(q*NL+l)*A+c+o;if(c+o<0||c+o>=A)continue;if(stamp[k]!=st){stamp[k]=st;cells[n].push_back(k);}}};
  for(auto&p:N[n].paths)for(int k:p)put(N[n].wc,k/A,k%A);for(int v:N[n].vias)for(int l=0;l<NL;l++)put(2,l,v);};
 vector<Fl>g(NL*A);vector<int>par(NL*A),seen(NL*A,0);int sid=0;vector<char>tgt(NL*A,0);D pres=0.4;const int di[]={1,1,0,-1,-1,-1,0,1},dj[]={0,1,1,1,0,-1,-1,-1};
 vector<int>fails(nn,0);
 auto route=[&](int n){auto&M=N[n];M.paths.clear();M.vias.clear();fails[n]=0;int id=M.id;
  vector<vector<int>>comp;for(int s:M.pshape){vector<int>c;auto&q=S[s];D x0,y0,x1,y1;if(q.kind==0){x0=q.a;y0=q.b;x1=q.c;y1=q.d;}else{x0=q.a-q.c/2;x1=q.a+q.c/2;y0=q.b-q.c/2;y1=q.b+q.c/2;}
   for(int j=ceil(y0/G);j<=y1/G;j++)for(int i=ceil(x0/G);i<=x1/G;i++){D x=i*G,y=j*G;bool in=q.kind==0?(x>q.a+.09&&x<q.c-.09&&y>q.b+.09&&y<q.d-.09):hypot(x-q.a,y-q.b)<.35;if(in)for(int l=0;l<NL;l++)if(q.mask>>l&1)c.push_back(l*A+j*W+i);}
   if(c.empty()){fprintf(stderr,"no cell in pad %s\n",M.name.c_str());continue;}comp.push_back(c);}
  auto&oc=own;int wc=M.wc;vector<int>tree=comp[0];set<int>left;for(size_t i=1;i<comp.size();i++)left.insert(i);bool stubdone=false;
  while(M.stub?!stubdone:!left.empty()){sid++;D bx0=1e9,by0=1e9,bx1=-1e9,by1=-1e9;for(int i:left)for(int k:comp[i]){tgt[k]=1;D x=k%A%W,y=k%A/W;bx0=min(bx0,x);bx1=max(bx1,x);by0=min(by0,y);by1=max(by1,y);}
   auto h=[&](int c)->Fl{if(M.stub)return 0;D x=c%W,y=c/W;D dx=max(max(bx0-x,x-bx1),0.),dy=max(max(by0-y,y-by1),0.);D a=min(dx,dy),b=max(dx,dy);return (b-a+1.414*a)*.95;};
   typedef pair<Fl,int>PI;priority_queue<PI,vector<PI>,greater<PI>>q;for(int k:tree){g[k]=0;seen[k]=sid;par[k]=k;q.push({h(k%A),k});}int end=-1;Fl bestc=1e9;
   while(!q.empty()){auto[f,k]=q.top();q.pop();int l=k/A,c=k%A;Fl gc=g[k];if(f>gc+h(c)+1e-3)continue;
    if(!M.stub&&tgt[k]){end=k;break;}
    bool vok=true;for(int m=0;m<NL;m++){int o=oc[2*NL+m][c];if(o!=FREE&&o!=id)vok=false;}
    Fl vcst=0;if(vok){for(int m=0;m<NL;m++)vcst+=pres*occ[2*NL+m][c]*10+hist[2*NL+m][c]*3;if(M.noisy)vcst+=qp[c]*8;}
    if(M.stub){if(gc>=bestc)break;if(vok&&gc+vcst<bestc){bestc=gc+vcst;end=k;}if(gc>80&&end<0&&gc>200)break;}
    int pk=par[k],pd=-1;if(pk!=k&&pk/A==l){int a=c-pk%A;for(int d=0;d<8;d++)if(a==dj[d]*W+di[d])pd=d;}
    for(int d=0;d<8;d++){int i=c%W+di[d],j=c/W+dj[d];if(i<0||j<0||i>=W||j>=H)continue;int m=j*W+i,km=l*A+m;int o=oc[wc*NL+l][m];if(o!=FREE&&o!=id)continue;if(pd>=0){int dd=abs(d-pd);dd=min(dd,8-dd);if(dd>=3)continue;}
     Fl cst=(d&1?1.41421f:1.f)*M.lc[l]*(1+hist[wc*NL+l][m]+(M.noisy?qp[m]:0)+(M.stub?0:qa[m]))*(1+pres*occ[wc*NL+l][m]);Fl e=gc+cst+((pd>=0&&d!=pd)?.7f:0.f);if(abs(seen[km])!=sid||e<g[km]-1e-4){g[km]=e;seen[km]=sid;par[km]=k;q.push({e+h(m),km});}}
    if(vok&&!M.stub)for(int m=0;m<NL;m++)if(m!=l){int km=m*A+c;Fl e=gc+14+vcst;if(abs(seen[km])!=sid||e<g[km]-1e-4){g[km]=e;seen[km]=sid;par[km]=k;q.push({e+h(c),km});}}
   }
   for(int i:left)for(int k:comp[i])tgt[k]=0;
   if(end<0){fails[n]++;if(M.stub)break;left.erase(left.begin());continue;}
   vector<int>p;for(int k=end;;k=par[k]){p.push_back(k);if(par[k]==k)break;}reverse(p.begin(),p.end());for(size_t i=1;i<p.size();i++)if(p[i]/A!=p[i-1]/A)M.vias.insert(p[i]%A);
   if(M.stub){M.vias.insert(end%A);stubdone=true;}
   else{int hit=-1;for(int i:left)for(int k:comp[i])if(k==end)hit=i;tree.insert(tree.end(),comp[hit].begin(),comp[hit].end());left.erase(hit);
    tree.insert(tree.end(),p.begin(),p.end());for(size_t i=0;i<p.size();i++)if(M.vias.count(p[i]%A))for(int m=0;m<NL;m++)tree.push_back(m*A+p[i]%A);}
   M.paths.push_back(p);}
 };
 auto over=[&](int n){int t=0;auto&M=N[n];for(auto&p:M.paths)for(int k:p)if(occ[M.wc*NL+k/A][k%A]>1)t++;for(int v:M.vias)for(int l=0;l<NL;l++)if(occ[2*NL+l][v]>1)t++;return t;};
 vector<int>ord(nn);iota(ord.begin(),ord.end(),0);mt19937 R(7);
 vector<vector<vector<int>>>bp;vector<set<int>>bv;int best=1e9;
 for(int it=0;it<iters;it++){int rer=0;if(it>0)shuffle(ord.begin(),ord.end(),R);for(int n:ord){if(it>0&&!fails[n]&&!over(n)&&R()%40)continue;rer++;addocc(n,-1);route(n);build(n);addocc(n,1);}
  int bad=0,cf=0,fl=0;for(int n=0;n<nn;n++){int o=over(n);bad+=o>0;cf+=o;fl+=fails[n];}
  if(bad+100*fl<best){best=bad+100*fl;bp.clear();bv.clear();for(auto&n:N){bp.push_back(n.paths);bv.push_back(n.vias);}}
  if(it%10==9||!(bad+fl))fprintf(stderr,"it %d rerouted %d nets-in-conflict %d cells %d fails %d\n",it,rer,bad,cf,fl);
  if(!bad&&!fl)break;
  for(int n=0;n<nn;n++){auto&M=N[n];for(auto&p:M.paths)for(int k:p){auto&v=occ[M.wc*NL+k/A][k%A];if(v>1)hist[M.wc*NL+k/A][k%A]+=.25;}for(int v:M.vias)for(int l=0;l<NL;l++)if(occ[2*NL+l][v]>1)hist[2*NL+l][v]+=.5;}
  pres=min(pres*1.12,60.);}
 for(int n=0;n<nn;n++){N[n].paths=bp[n];N[n].vias=bv[n];}
 for(int n=0;n<nn;n++){addocc(n,-1);}
 for(int n=0;n<nn;n++){build(n);addocc(n,1);}
 for(int n=0;n<nn;n++){auto&M=N[n];if(over(n))printf("X %s\n",M.name.c_str());if(fails[n])printf("F %s\n",M.name.c_str());
  for(auto&p:M.paths){size_t s=0;auto emit=[&](size_t a,size_t b){if(b<=a)return;printf("T %s %d %g",M.name.c_str(),p[a]/A,M.w);auto pt=[&](size_t i){printf(" %.1f %.1f",(p[i]%A%W)*G,(p[i]%A/W)*G);};pt(a);for(size_t i=a+1;i<b;i++)if(p[i]-p[i-1]!=p[i+1]-p[i])pt(i);pt(b);puts("");};
   for(size_t i=1;i<p.size();i++)if(p[i]/A!=p[i-1]/A){emit(s,i-1);s=i;}emit(s,p.size()-1);}
  for(int v:M.vias)printf("V %s %.1f %.1f\n",M.name.c_str(),(v%W)*G,(v/W)*G);}
}
