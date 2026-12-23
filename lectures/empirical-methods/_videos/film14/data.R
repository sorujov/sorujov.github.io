# writes data.json for scene.py; run in the lecture folder 14-prediction-not-causation
suppressMessages(library(glmnet)); h<-read.csv("data/ames.csv",stringsAsFactors=TRUE);set.seed(2027);train<-sample(nrow(h),1000)
set.seed(2);i<-sample(train,30);x<-h$Gr_Liv_Area/1000;p<-h$Sale_Price/1000;te<-setdiff(which(x>=min(x[i])&x<=max(x[i])),i);gx<-seq(min(x[i]),max(x[i]),length.out=161)
F<-lapply(1:9,function(k)lm(p~poly(x,k),data.frame(p=p[i],x=x[i])));pr<-function(m,x)predict(m,data.frame(x=x))
o<-list(x=x[i],y=p[i],gx=gx,f=lapply(F,function(m)unname(pr(m,gx))),e1=sapply(F,function(m)sqrt(mean(resid(m)^2))),e2=sapply(F,function(m)sqrt(mean((p[te]-pr(m,x[te]))^2))))
set.seed(9);s<-sample(te,70);o$nx<-x[s];o$ny<-p[s]
y<-log(h$Sale_Price);H<-h[names(h)!="Sale_Price"];X<-model.matrix(~.,H)[,-1];X<-X[,apply(X[train,],2,sd)>0]
set.seed(2027);R<-sapply(1:10,function(r){i<-sample(train,500);m<-cv.glmnet(X[i,],y[i]);c(m$lambda.min,as.matrix(coef(m,s="lambda.min"))["Central_AirY",],sqrt(mean((predict(m,X[-train,],s="lambda.min")-y[-train])^2)))})
o$ten<-t(R)
set.seed(2027);i<-sample(train,500);j<-which(colnames(X)=="Central_AirY");L<-10^seq(-.3,-5,length=25);A<-seq(0,.12,length=7)
o$L<-L;o$A<-A;o$err<-t(sapply(A,function(q){m<-glmnet(X[i,-j],y[i]-q*X[i,j],lambda=L,thresh=1e-9,maxit=1e6);P<-predict(m,X[-train,-j],s=L)+q*X[-train,j];unname(sqrt(colMeans((P-y[-train])^2)))}))
jsonlite::write_json(o,"/home/claude/films/e14/data.json",digits=6,auto_unbox=TRUE);print(round(o$err[c(1,6),],3));print(round(o$ten,3))
