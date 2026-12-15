// ARAB bytecode VM v1 (C++17). No CPython or native extension loading.
#include <algorithm>
#include <cmath>
#include <cstdint>
#include <cstring>
#include <fstream>
#include <iomanip>
#include <iostream>
#include <limits>
#include <locale>
#include <memory>
#include <sstream>
#include <stdexcept>
#include <unordered_map>
#include <variant>
#include <vector>
#ifdef _WIN32
#include <windows.h>
#include <filesystem>
#endif
using I=int64_t; using U=uint32_t; using S=std::string;
static void require(bool b,const char* msg){if(!b)throw std::runtime_error(msg);}
enum Op { Nil,True,False,Int,Float,Text,Load,Store,Pop,Dup,Swap,Neg,Not,Add,Sub,Mul,Div,Mod,Pow,Eq,Ne,Lt,Le,Gt,Ge,Jump,Jf,Jt,Call,Closure,Ret,List,Index,Length,Print,Input,RepeatCount };
struct Ins {unsigned op;U line;I arg;};
struct Code {std::vector<U> params;std::vector<Ins> ops;};
struct Program {std::vector<S> strings;std::vector<Code> units;};
struct Reader {
 S data;size_t p=0;
 uint64_t read(unsigned n){require(n<=data.size()-p,"ملف Bytecode مبتور");uint64_t x=0;for(unsigned i=0;i<n;++i)x|=uint64_t((unsigned char)data[p++])<<(8*i);return x;}
 U count(U max){auto n=read(4);require(n<=max,"تجاوز حد صيغة Bytecode");return U(n);}
 S text(){auto n=count(2*1024*1024);require(n<=data.size()-p,"نص مبتور");auto s=data.substr(p,n);p+=n;return s;}
};
Program decode(S raw){
 Reader r{std::move(raw)};require(r.data.compare(0,8,S("ARBC\1\0\0\0",8))==0,"صيغة أو إصدار Bytecode غير صالح");r.p=8;Program p;
 for(U n=r.count(65535);n--; )p.strings.push_back(r.text());
 U f=r.count(16384);require(f>0,"لا توجد وحدة رئيسية");
 for(U i=0;i<f;++i){Code c;for(U n=r.count(512);n--;)c.params.push_back(r.count(65535));
  for(U n=r.count(600000);n--;){unsigned op=r.read(1);U line=r.read(4);auto bits=r.read(8);I arg;std::memcpy(&arg,&bits,8);require(op<=RepeatCount,"تعليمة غير معروفة");c.ops.push_back({op,line,arg});}
  require(!c.ops.empty(),"وحدة فارغة");p.units.push_back(std::move(c));}
 require(r.p==r.data.size() && p.units.front().params.empty(),"ترويسة الوحدة غير صالحة");
 for(auto& c:p.units){for(auto a:c.params)require(a<p.strings.size(),"اسم معامل غير صالح");for(auto x:c.ops){
  if(x.op==Text||x.op==Load||x.op==Store)require(x.arg>=0&&uint64_t(x.arg)<p.strings.size(),"مرجع نص غير صالح");
  if(x.op==Jump||x.op==Jf||x.op==Jt)require(x.arg>=0&&uint64_t(x.arg)<c.ops.size(),"وجهة قفز غير صالحة");
  if(x.op==Closure)require(x.arg>0&&uint64_t(x.arg)<p.units.size(),"مرجع دالة غير صالح");
  if(x.op==Call||x.op==List||x.op==Length||x.op==Print||x.op==Input)require(x.arg>=0&&x.arg<=4096,"عدد وسائط غير صالح");
 }}return p;
}
struct Fn{U code;U env;};
struct V; using Arr=std::vector<V>;using A=std::shared_ptr<const Arr>;
struct V:std::variant<std::monostate,bool,I,double,S,Fn,A>{using variant::variant;};
template<class T> const T* get(const V& v){return std::get_if<T>(&v);}
static bool truth(const V& v){if(auto x=get<bool>(v))return *x;if(auto x=get<I>(v))return *x!=0;if(auto x=get<double>(v))return *x!=0;if(auto x=get<S>(v))return !x->empty();if(auto x=get<A>(v))return !(*x)->empty();return v.index()!=0;}
static S show(const V& v,unsigned depth=0){require(depth<64,"قائمة متداخلة فوق الحد");if(auto x=get<S>(v))return *x;if(auto x=get<I>(v))return std::to_string(*x);if(auto x=get<double>(v)){std::ostringstream s;s<<std::setprecision(16)<<*x;auto t=s.str();if(t.find_first_of(".eE")==S::npos)t+=".0";return t;}if(auto x=get<bool>(v))return *x?"True":"False";if(auto x=get<A>(v)){S s="[";for(auto& y:**x){if(s.size()>1)s+=", ";s+=show(y,depth+1);require(s.size()<1024*1024,"نص عرض كبير");}return s+"]";}return v.index()==0?"فارغ":"<دالة>";}
static I exact(const V& v){auto i=get<I>(v);require(i!=nullptr,"يلزم عدد صحيح");return *i;}
static bool numeric(const V& v){return get<I>(v)||get<double>(v);}
static double decimal(const V& v){if(auto x=get<double>(v))return *x;return double(exact(v));}
static V checked_float(double n){require(std::isfinite(n),"نتيجة عددية غير محدودة");return n;}
static I checked(unsigned op,I a,I b){I out=0;bool bad=op==Add?__builtin_add_overflow(a,b,&out):op==Sub?__builtin_sub_overflow(a,b,&out):__builtin_mul_overflow(a,b,&out);require(!bad,"تجاوز نطاق int64");return out;}
static int compare_numbers(const V& a,const V& b){
 if(get<I>(a)&&get<I>(b)){I x=exact(a),y=exact(b);return (x>y)-(x<y);}
 if(get<I>(a)){I x=exact(a);double y=decimal(b);if(y>=0x1p63)return -1;if(y< -0x1p63)return 1;I i=I(y);return x!=i?(x>i?1:-1):(double(i)>y)-(double(i)<y);}
 if(get<I>(b))return -compare_numbers(b,a);
 double x=decimal(a),y=decimal(b);return (x>y)-(x<y);
}
static bool equal(const V&a,const V&b,unsigned d=0){require(d<64,"مقارنة قائمة فوق حد التداخل");if(numeric(a)&&numeric(b))return compare_numbers(a,b)==0;if(a.index()!=b.index())return false;if(auto x=get<bool>(a))return *x==*get<bool>(b);if(auto x=get<S>(a))return *x==*get<S>(b);if(auto x=get<A>(a)){auto y=*get<A>(b);if((*x)->size()!=y->size())return false;for(size_t i=0;i<y->size();++i)if(!equal((**x)[i],(*y)[i],d+1))return false;return true;}if(auto x=get<Fn>(a)){auto y=get<Fn>(b);return x->code==y->code&&x->env==y->env;}return true;}
static V binary(unsigned op,const V&a,const V&b){
 if(op==Eq||op==Ne)return equal(a,b)==(op==Eq);
 if(op==Add&&get<S>(a)&&get<S>(b)){auto& x=*get<S>(a);auto& y=*get<S>(b);require(x.size()+y.size()<=1024*1024,"نص أكبر من الحد");return x+y;}
 if(op>=Lt&&op<=Ge){int c;if(numeric(a)&&numeric(b))c=compare_numbers(a,b);else{auto x=get<S>(a),y=get<S>(b);require(x&&y,"قيم غير قابلة للترتيب");c=x->compare(*y);}return op==Lt?c<0:op==Le?c<=0:op==Gt?c>0:c>=0;}
 if(get<I>(a)&&get<I>(b)&&op!=Div){I x=exact(a),y=exact(b);if(op<=Mul)return checked(op,x,y);if(op==Mod){require(y!=0,"قسمة على صفر");if(y==-1)return I(0);I m=x%y;return m&&((m<0)!=(y<0))?m+y:m;}if(op==Pow&&y>=0){I z=1;while(y){if(y&1)z=checked(Mul,z,x);y>>=1;if(y)x=checked(Mul,x,x);}return z;}}
 double x=decimal(a),y=decimal(b);if(op==Div||op==Mod)require(y!=0,"قسمة على صفر");if(op==Mod){auto m=std::fmod(x,y);return checked_float(m&&((m<0)!=(y<0))?m+y:m);}return checked_float(op==Add?x+y:op==Sub?x-y:op==Mul?x*y:op==Div?x/y:std::pow(x,y));
}
static std::vector<size_t> offsets(const S& s){std::vector<size_t> out;for(size_t i=0;i<s.size();++i)if((static_cast<unsigned char>(s[i])&0xc0)!=0x80)out.push_back(i);out.push_back(s.size());return out;}
struct Env {U parent;std::unordered_map<U,V> values;};
struct Frame{U code,env;size_t ip,base;};
struct VM{
 const Program& p;std::vector<Env> envs{{UINT32_MAX,{}}};std::vector<Frame> frames{{0,0,0,0}};std::vector<V> stack;U line=0;uint64_t steps=0;size_t budget=0;
 explicit VM(const Program& program): p(program) {}
 void charge(size_t n){budget+=n;require(budget<=96*1024*1024,"استُنفدت ميزانية تخصيص القيم التراكمية");}
 V pop(){require(stack.size()>frames.back().base,"مكدس قيم ناقص");V v=std::move(stack.back());stack.pop_back();return v;}
 void push(V v){require(stack.size()<65536,"تجاوز حد مكدس القيم");if(auto s=get<S>(v))charge(s->size());stack.push_back(std::move(v));}
 Arr args(size_t n){require(n<=stack.size()-frames.back().base,"وسائط ناقصة");Arr a(n);for(size_t i=n;i--;)a[i]=pop();return a;}
 void run(){while(!frames.empty()){
  require(++steps<=20000000,"تجاوز حد تنفيذ التعليمات");auto& f=frames.back();auto& c=p.units[f.code];require(f.ip<c.ops.size(),"خروج من نطاق التعليمات");auto x=c.ops[f.ip++];line=x.line;auto a=x.arg;
  switch(x.op){
  case Nil:push(V{});break;case True:push(true);break;case False:push(false);break;case Int:push(a);break;
  case Float:{double n;std::memcpy(&n,&a,8);push(checked_float(n));break;}
  case Text:push(p.strings[a]);break;
  case Load:{U e=f.env;for(;e!=UINT32_MAX;e=envs[e].parent){auto i=envs[e].values.find(U(a));if(i!=envs[e].values.end()){push(i->second);break;}}if(e==UINT32_MAX)throw std::runtime_error("اسم غير معرّف: "+p.strings[a]);break;}
  case Store:{auto value=pop();auto& m=envs[f.env].values;if(m.find(a)==m.end())charge(96);m[U(a)]=std::move(value);break;}
  case Pop:pop();break;case Dup:{auto v=pop();push(v);push(std::move(v));break;}
  case Swap:{auto b=pop(),v=pop();push(std::move(b));push(std::move(v));break;}
  case Neg:{auto v=pop();if(auto i=get<I>(v))push(checked(Sub,0,*i));else push(checked_float(-decimal(v)));break;}
  case Not:push(!truth(pop()));break;
  case RepeatCount:{auto v=pop();require(exact(v)>=0,"عدد مرات التكرار يجب أن يكون صحيحاً غير سالب");push(std::move(v));break;}
  case Add:case Sub:case Mul:case Div:case Mod:case Pow:case Eq:case Ne:case Lt:case Le:case Gt:case Ge:{auto b=pop(),v=pop();push(binary(x.op,v,b));break;}
  case Jump:f.ip=a;break;case Jf:case Jt:if(truth(pop())==(x.op==Jt))f.ip=a;break;
  case Closure:push(Fn{U(a),f.env});break;
  case Call:{auto argv=args(a);auto fn=pop();auto ref=get<Fn>(fn);require(ref!=nullptr,"القيمة ليست دالة");auto& params=p.units[ref->code].params;require(params.size()==argv.size(),"عدد معاملات غير مطابق");require(frames.size()<256&&envs.size()<100000,"تجاوز حد النداءات أو النطاقات");charge(128+96*argv.size());Env e{ref->env,{}};for(size_t i=0;i<params.size();++i)e.values[params[i]]=std::move(argv[i]);envs.push_back(std::move(e));frames.push_back({ref->code,U(envs.size()-1),0,stack.size()});break;}
  case Ret:{auto v=pop();stack.resize(f.base);frames.pop_back();if(!frames.empty())push(std::move(v));break;}
  case List:charge(64+sizeof(V)*a);push(std::make_shared<const Arr>(args(a)));break;
  case Index:{auto i=exact(pop());auto v=pop();if(auto list=get<A>(v)){I n=(*list)->size();if(i<0)i+=n;require(i>=0&&i<n,"فهرس خارج النطاق");push((**list)[i]);}else if(auto s=get<S>(v)){auto pos=offsets(*s);I n=pos.size()-1;if(i<0)i+=n;require(i>=0&&i<n,"فهرس خارج النطاق");push(s->substr(pos[i],pos[i+1]-pos[i]));}else throw std::runtime_error("الفهرسة تتطلب قائمة أو نصاً");break;}
  case Length:{require(a==1,"طول يقبل وسيطاً واحداً");auto v=pop();if(auto s=get<S>(v))push(I(offsets(*s).size()-1));else if(auto l=get<A>(v))push(I((*l)->size()));else throw std::runtime_error("طول يتطلب قائمة أو نصاً");break;}
  case Print:{auto v=args(a);for(size_t i=0;i<v.size();++i){if(i)std::cout<<' ';std::cout<<show(v[i]);}std::cout<<std::endl;push(V{});break;}
  case Input:{require(a<=1,"اسأل يقبل وسيطاً واحداً");if(a)std::cout<<show(pop())<<std::flush;S s;char ch;while(std::cin.get(ch)&&ch!='\n'){require(s.size()<1024*1024,"مدخل أطول من الحد");s+=ch;}require(!s.empty()||!std::cin.eof(),"انتهى الإدخال قبل استلام البيانات");if(!s.empty()&&s.back()=='\r')s.pop_back();push(std::move(s));break;}
  }
 }}
};
#ifdef _WIN32
int wmain(int argc,wchar_t** argv){SetConsoleCP(CP_UTF8);SetConsoleOutputCP(CP_UTF8);
#else
int main(int argc,char** argv){
#endif
 if(argc!=2){std::cerr<<"الاستخدام: arab-vm ملف.arbc\n";return 2;}
 U line=0;
 try{
#ifdef _WIN32
 std::ifstream file(std::filesystem::path(argv[1]),std::ios::binary);
#else
 std::ifstream file(argv[1],std::ios::binary);
#endif
 require(bool(file),"تعذر فتح ملف Bytecode");S raw(8*1024*1024+1,'\0');file.read(raw.data(),raw.size());require(!file.bad()&&file.gcount()<=8*1024*1024,"فشل قراءة Bytecode أو تجاوز 8 MiB");raw.resize(file.gcount());const auto p=decode(std::move(raw));VM vm{p};try{vm.run();}catch(...){line=vm.line;throw;}return 0;
 }catch(const std::exception& e){std::cerr<<"عرب VM — خطأ في السطر "<<line<<": "<<e.what()<<'\n';return 1;}
}
