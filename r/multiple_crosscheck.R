a <- commandArgs(trailingOnly=TRUE)
res <- list()
for (lab in c('A','B')) {
 d <- read.csv(file.path(a[1],paste0('design_',lab,'.csv')),check.names=FALSE)
 y <- d$response_G3; X <- as.matrix(d[,names(d)!='response_G3',drop=FALSE]); f <- lm.fit(X,y)
 if (f$rank != ncol(X)) stop('Rank deficient')
 Q <- qr.Q(f$qr); h <- rowSums(Q[,seq_len(f$rank),drop=FALSE]^2)
 bread <- solve(crossprod(X)); u <- f$residuals/(1-h)
 cov3 <- bread %*% crossprod(X*u) %*% bread
 res[[lab]] <- data.frame(model=lab,term=colnames(X),beta_R=as.numeric(f$coefficients),se_hc3_R=sqrt(diag(cov3)))
}
write.csv(do.call(rbind,res),file.path(a[1],'multiple_results.csv'),row.names=FALSE)
