#include <bits/stdc++.h>
using namespace std; typedef double D;
struct Part{string n;int fix;D x,y;int r,np;D b[4][4];vector<int>net;vector<array<D,8>>p;};
struct Pr{int a,ap,b,bp;D lim,w;};struct Aw{int a,b;D d;};
int main(int c,char**v){mt19937_64 R(atoi(v[2]));D secs=atof(v[3]);ifstream f(v[1]);int N,M,K;f>>N>>M>>K;vector<D>W(K);for(auto&w:W)f>>w;vector<Part>P(N);
 for(auto&p:P){f>>p.n>>p.fix>>p.x>>p.y>>p.r>>p.np;for(auto&q:p.b)for(auto&x:q)f>>x;p.net.resize(p.np);p.p.resize(p.np);for(int i=0;i<p.np;i++){f>>p.net[i];for(auto&x:p.p[i])f>>x;}}
 int no;f>>no;vector<array<D,4>>O(no);for(auto&o:O)for(auto&x:o)f>>x;int nt;f>>nt;vector<vector<array<D,2>>>T(K);for(int i=0;i<nt;i++){int n;D x,y;f>>n>>x>>y;T[n].push_back({x,y});}
 int npr;f>>npr;vector<Pr>pr(npr);for(auto&p:pr)f>>p.a>>p.ap>>p.b>>p.bp>>p.lim>>p.w;int na;f>>na;vector<Aw>aw(na);for(auto&a:aw)f>>a.a>>a.b>>a.d;D X0,X1,Y0,Y1;f>>X0>>X1>>Y0>>Y1;
 vector<vector<pair<int,int>>>np(K);vector<vector<int>>pn(N),pp(N),pa(N);for(int i=0;i<N;i++)for(int k=0;k<P[i].np;k++)if(P[i].net[k]>=0&&W[P[i].net[k]]>0){np[P[i].net[k]].push_back({i,k});pn[i].push_back(P[i].net[k]);}
 for(auto&q:pn){sort(q.begin(),q.end());q.erase(unique(q.begin(),q.end()),q.end());}
 for(int i=0;i<npr;i++){pp[pr[i].a].push_back(i);pp[pr[i].b].push_back(i);}for(int i=0;i<na;i++){pa[aw[i].a].push_back(i);pa[aw[i].b].push_back(i);}
 if(c>4){ifstream g(v[4]);string n;D x,y;int r;map<string,int>ix;for(int i=0;i<N;i++)ix[P[i].n]=i;while(g>>n>>x>>y>>r)if(ix.count(n)&&!P[ix[n]].fix){auto&p=P[ix[n]];p.x=x;p.y=y;p.r=r/90%4;}}
 else for(auto&p:P)if(!p.fix){p.x=X0+3+(X1-X0-6)*(R()%1000/1000.);p.y=Y0+3+(Y1-Y0-25)*(R()%1000/1000.);p.r=R()%4;}
 D ST=1;D GAP=c>5?atof(v[5]):0.45;
 auto ov=[](D a0,D a1,D a2,D a3,D b0,D b1,D b2,D b3,D g){D w=min(a2,b2)-max(a0,b0)+g,h=min(a3,b3)-max(a1,b1)+g;if(w<=0||h<=0)return 0.;return min(w,h)*(1+.25*max(w,h));};
 auto geo=[&](int i){auto&p=P[i];auto*b=p.b[p.r];D a0=p.x+b[0],a1=p.y+b[1],a2=p.x+b[2],a3=p.y+b[3];D t=0;D e=.15;t+=25*(max(0.,X0+e-a0)+max(0.,Y0+e-a1)+max(0.,a2-X1+e)+max(0.,a3-Y1+e));for(auto&o:O)t+=25*ov(a0,a1,a2,a3,o[0],o[1],o[2],o[3],0);
  for(int j=0;j<N;j++)if(j!=i){auto&q=P[j];auto*d=q.b[q.r];D b0=q.x+d[0],b1=q.y+d[1],b2=q.x+d[2],b3=q.y+d[3];if(a0>b2+GAP||b0>a2+GAP||a1>b3+GAP||b1>a3+GAP)continue;t+=25*ov(a0,a1,a2,a3,b0,b1,b2,b3,.02)+1.2*ov(a0,a1,a2,a3,b0,b1,b2,b3,GAP);}return t*ST;};
 auto hard=[&](int i){auto&p=P[i];auto*b=p.b[p.r];D a0=p.x+b[0],a1=p.y+b[1],a2=p.x+b[2],a3=p.y+b[3];D t=max(0.,X0+.1-a0)+max(0.,Y0+.1-a1)+max(0.,a2-X1+.1)+max(0.,a3-Y1+.1);for(auto&o:O)t+=ov(a0,a1,a2,a3,o[0],o[1],o[2],o[3],0);for(int j=0;j<N;j++)if(j!=i){auto&q=P[j];auto*d=q.b[q.r];t+=ov(a0,a1,a2,a3,q.x+d[0],q.y+d[1],q.x+d[2],q.y+d[3],0);}return t;};
 vector<D>L(K,0);
 auto mst=[&](int n){static D X[64],Y[64],ds[64];int m=0;for(auto&q:np[n]){auto&p=P[q.first];auto&a=p.p[q.second];X[m]=p.x+a[2*p.r];Y[m++]=p.y+a[2*p.r+1];}for(auto&t:T[n]){X[m]=t[0];Y[m++]=t[1];}if(m<2)return 0.;for(int i=1;i<m;i++)ds[i]=1e9;D t=0;int c=0;ds[0]=-1;for(int s=1;s<m;s++){int b=-1;for(int i=1;i<m;i++)if(ds[i]>=0){D d=fabs(X[i]-X[c])+fabs(Y[i]-Y[c]);if(d<ds[i])ds[i]=d;if(b<0||ds[i]<ds[b])b=i;}t+=ds[b];ds[b]=-1;c=b;}return t*W[n];};
 auto pair_=[&](int i){D t=0;auto&q=pr[i];auto&a=P[q.a];auto&b=P[q.b];D h=hypot(a.x+a.p[q.ap][2*a.r]-b.x-b.p[q.bp][2*b.r],a.y+a.p[q.ap][2*a.r+1]-b.y-b.p[q.bp][2*b.r+1]);t+=.5*h+(h>q.lim?8*(h-q.lim):0);return t;};
 auto away=[&](int i){auto&q=aw[i];D h=hypot(P[q.a].x-P[q.b].x,P[q.a].y-P[q.b].y);return h<q.d?3*(q.d-h):0.;};
 for(int n=0;n<K;n++)L[n]=mst(n);
 vector<int>mv;for(int i=0;i<N;i++)if(!P[i].fix)mv.push_back(i);
 auto t0=chrono::steady_clock::now();D T0=c>4?(c>6?atof(v[6]):1.5):25,T1=.08,TT=T0;long it=0;D fr=0;auto rnd=[&]{return (R()>>11)*(1./9007199254740992.);};
 auto local=[&](int i){D t=geo(i);for(int k:pp[i])t+=pair_(k);for(int k:pa[i])t+=away(k);return t;};
 vector<pair<int,D>>sv;
 while(1){if(it++%2048==0){fr=chrono::duration<D>(chrono::steady_clock::now()-t0).count()/secs;if(fr>=1)break;TT=T0*pow(T1/T0,fr);ST=.2+2.2*fr;}
  D u=rnd();int i=mv[R()%mv.size()];
  if(u<.12){int j=mv[R()%mv.size()];if(i==j)continue;D o=local(i)+local(j);auto s1=P[i],s2=P[j];(void)s1;D ax=P[i].x,ay=P[i].y,bx=P[j].x,by=P[j].y;int ar=P[i].r,br=P[j].r;P[i].x=bx;P[i].y=by;P[j].x=ax;P[j].y=ay;if(P[i].np==P[j].np){P[i].r=br;P[j].r=ar;}D nw=local(i)+local(j);sv.clear();D dl=0;for(int q:{i,j})for(int n:pn[q]){D l=mst(n);if(l!=L[n]){sv.push_back({n,L[n]});dl+=l-L[n];L[n]=l;}}
   D d=nw-o+dl;if(d>0&&rnd()>=exp(-d/TT)){P[i].x=ax;P[i].y=ay;P[j].x=bx;P[j].y=by;P[i].r=ar;P[j].r=br;for(int k=sv.size()-1;k>=0;k--)L[sv[k].first]=sv[k].second;}continue;}
  D o=local(i),ax=P[i].x,ay=P[i].y;int ar=P[i].r;D s=max(.1,28*pow(1-fr,1.6));if(u<.3)P[i].r=R()%4;if(u>.2){P[i].x+=(rnd()-.5)*min(s,28.);P[i].y+=(rnd()-.5)*s*2;}
  P[i].x=round(P[i].x*20)/20;P[i].y=round(P[i].y*20)/20;if(P[i].x<X0||P[i].x>X1||P[i].y<Y0||P[i].y>Y1){P[i].x=ax;P[i].y=ay;P[i].r=ar;continue;}
  D nw=local(i);sv.clear();D dl=0;for(int n:pn[i]){D l=mst(n);sv.push_back({n,L[n]});dl+=l-L[n];L[n]=l;}D d=nw-o+dl;if(d>0&&rnd()>=exp(-d/TT)){P[i].x=ax;P[i].y=ay;P[i].r=ar;for(auto&q:sv)L[q.first]=q.second;}}
 D wl=0,h=0,pt=0,at=0;for(D l:L)wl+=l;for(int i:mv)h+=hard(i);for(int i=0;i<npr;i++)pt+=pair_(i);for(int i=0;i<na;i++)at+=away(i);
 fprintf(stderr,"seed %s it %ld wire %.0f hard %.3f pairs %.1f away %.1f\n",v[2],it,wl,h,pt,at);
 for(auto&p:P)printf("%s %.2f %.2f %d\n",p.n.c_str(),p.x,p.y,p.r*90);}
