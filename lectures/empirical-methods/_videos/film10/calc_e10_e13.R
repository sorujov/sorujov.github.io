d<-read.csv("10-event-studies/data/alphabet_2015.csv");d0<-which(d$date=="2015-08-11");est<-setdiff(1:59,which(d$date=="2015-07-17"))
m<-lm(goog~sp500,d[est,]);print(c(d0,nrow(d),coef(m),sigma(m)*100));x<-100*c(d$goog[d0],d$sp500[d0],predict(m,d[d0,]));print(c(x,x[1]-x[3]))
ar<-100*(d$goog-predict(m,d));print(round(ar,1));for(w in list(0,-5:5))print(c(sum(ar[d0+w]),sum(ar[d0+w])/100/(sigma(m)*sqrt(length(w)))))
b<-read.csv("10-event-studies/data/banks_2013_2018.csv")
f<-function(e,y){s<-(e-70):(e-11);X<-cbind(1,b$market[s]);a<-solve(crossprod(X),crossprod(X,y[s]));y[e]-a[1]-a[2]*b$market[e]}
ok<-(which(!is.na(b$GOOG))[1]+70):nrow(b);a<-100*sapply(ok,f,y=b$GOOG);e<-a[b$date[ok]=="2015-08-11"];print(c(length(a),e,sum(abs(a)>=e),mean(abs(a)<2)));print(cbind(b$date[ok],round(a,1))[abs(a)>=e,])
cat("---11\n")
h<-read.csv("11-threats-and-answers/data/pension401k.csv");x<-c("income","I(income^2)","age","I(age^2)","married","family_size","male")
full<-lm(reformulate(c("eligible",x),"net_assets"),h);tt<-summary(full)$coef["eligible",];df<-full$df.residual;k<-tt[2]*sqrt(df);print(c(nrow(h),tt[1:3],k,df))
part<-function(y,drop,c0){a<-deviance(lm(reformulate(c0,y),h));b<-deviance(lm(reformulate(setdiff(c0,drop),y),h));(b-a)/b}
for(v in list(x[1:2],x[3:4])){r<-c(part("eligible",v,x),part("net_assets",v,c("eligible",x)));print(c(r,left=tt[[1]]-k*sqrt(r[1]*r[2]/(1-r[1]))))}
f2<-tt[3]^2/df;print(c(RV=(sqrt(f2^2+4*f2)-f2)/2))
cat("---12\n");i<-read.csv("12-peers-networks-mobility/data/insurance.csv");print(c(coef(lm(early_rate~nudged+admin_village,i))[2],coef(lm(bought~nudged+admin_village,i))[2]))
cat("---13\n");g<-read.csv("13-countries-and-shocks/data/growth.csv");print(dim(g));st<-c("log_gdp0","school_m","log_life","invest","gov+black_mkt+instability","terms_trade+decade")
for(j in 1:6){m<-lm(reformulate(st[1:j],"growth"),g);print(round(c(coef(m)[2:3],summary(m)$coef[2,2:3],summary(m)$r.sq),2))}
X<-as.matrix(g[,4:16]);y<-g$growth;print(cor(g$log_gdp0,g$school_m))
for(v in c("log_gdp0","school_f")){o<-setdiff(colnames(X),v);T<-t(sapply(0:4095,function(k){Z<-cbind(1,X[,c(v,o[bitwAnd(k,2^(0:11))>0])]);f<-.lm.fit(Z,y);V<-chol2inv(f$qr[1:ncol(Z),])*sum(f$residuals^2)/(length(y)-ncol(Z));c(f$coef[2],f$coef[2]/sqrt(V[2,2]))}));print(c(neg=mean(T[,1]<0),sn=mean(T[,2]< -1.96),sp=mean(T[,2]>1.96)))}
