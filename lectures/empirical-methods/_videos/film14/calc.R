library(glmnet)
h<-read.csv("data/ames.csv",stringsAsFactors=TRUE);set.seed(2027);train<-sample(nrow(h),1000)
set.seed(2);i<-sample(train,30);x<-h$Gr_Liv_Area/1000;p<-h$Sale_Price/1000;te<-setdiff(which(x>=min(x[i])&x<=max(x[i])),i)
for(k in 1:9){m<-lm(p~poly(x,k),data.frame(p=p[i],x=x[i]));cat(k,sqrt(mean(resid(m)^2)),sqrt(mean((p[te]-predict(m,data.frame(x=x[te])))^2)),"\n")}
y<-log(h$Sale_Price);H<-h[names(h)!="Sale_Price"];X1<-model.matrix(~.,H)[,-1];X1<-X1[,apply(X1[train,],2,sd)>0]
rm<-function(a,b)sqrt(mean((a-b)^2));set.seed(2027)
S<-t(replicate(10,{i<-sample(train,500);m<-cv.glmnet(X1[i,],y[i]);c(rm(predict(m,X1[-train,],s="lambda.min"),y[-train]),as.matrix(coef(m,s="lambda.min"))["Central_AirY",],log10(m$lambda.min))}));print(round(S,3))
print(mean(X1[,"Central_AirY"]))
set.seed(2027);i<-sample(train,500);j<-which(colnames(X1)=="Central_AirY");L<-10^seq(0,-5,length=16)
surf<-function(X,i,j){a<-seq(0,.12,.02);t(sapply(a,function(q){m<-glmnet(X[i,-j],y[i]-q*X[i,j],lambda=L,thresh=1e-9,maxit=1e6);P<-predict(m,X[-train,-j],s=L)+q*X[-train,j];sqrt(colMeans((P-y[-train])^2))}))}
print(round(L,5));print(round(surf(X1,i,j),3))
num<-names(H)[sapply(H,is.numeric)];f<-reformulate(c(".",paste0("(",paste(num,collapse="+"),")^2"),paste0("I(",num,"^2)")));X<-model.matrix(f,H)[,-1];X<-X[,apply(X[train,],2,sd)>0]
cat(ncol(X),"\n");print(round(surf(X,train,which(colnames(X)=="Central_AirY")),3))
