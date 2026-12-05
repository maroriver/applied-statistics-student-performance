
a <- commandArgs(trailingOnly=TRUE)
d <- read.csv(a[1], sep=';', check.names=FALSE)
f <- d$G3[d$sex=='F']; m <- d$G3[d$sex=='M']
res <- c(mean=mean(d$G3), sd=sd(d$G3), welch_t=unname(t.test(f,m)$statistic), welch_p=t.test(f,m)$p.value, paired_t=unname(t.test(d$G3,d$G1,paired=TRUE)$statistic), paired_p=t.test(d$G3,d$G1,paired=TRUE)$p.value, welch_F=unname(oneway.test(G3~factor(studytime),d)$statistic), welch_F_p=oneway.test(G3~factor(studytime),d)$p.value, pearson=cor(d$absences,d$G3), spearman=cor(d$absences,d$G3,method='spearman'))
fit <- lm(G3~absences,d); res <- c(res,ols_intercept=unname(coef(fit)[1]),ols_absences=unname(coef(fit)[2]))
p <- prcomp(d[,c('age','absences','G1','G2')],scale.=TRUE); v <- p$sdev^2/sum(p$sdev^2); names(v)<-paste0('pc',1:4); res<-c(res,v)
write.csv(data.frame(metric=names(res),value=as.numeric(res)),a[2],row.names=FALSE)
