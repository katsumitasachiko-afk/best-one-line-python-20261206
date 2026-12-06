ledger=[19,27,49,13];total,weighted=100,248;error=sum(ledger)-total;print(ledger,end=' -> ');ledger[(sum(i*x for i,x in enumerate(ledger,1))-weighted)//(error or 1)-1]-=error;print(ledger)
