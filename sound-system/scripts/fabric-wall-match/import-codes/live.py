import re,sys,subprocess,html
U='https://fbfh.trade.gov.tw/fh/ap/queryCCCRegFormf.do'
def q(codes,out):
    args=['curl','-sL','-m','60','-b','jar.txt','-c','jar.txt','-A','Mozilla/5.0','-e',U,
     '--data-urlencode','state=queryAll','--data-urlencode','queryAllFlag=false','--data-urlencode','progID=QueryCCCRegFormF',
     '--data-urlencode','q_goodCodeType=1','--data-urlencode','isFromPrint=N','--data-urlencode','isSetError=Y',
     '--data-urlencode','q_ieType=1','--data-urlencode','q_regCode=','--data-urlencode','q_cName=','--data-urlencode','q_eName=','--data-urlencode','currentPage=1','--data-urlencode','pageSize=200']
    for i in range(5):
        args+=['--data-urlencode','q_goodCode%d=%s'%(i+1,codes[i] if i<len(codes) else '')]
    args+=[U,'-o',out]
    subprocess.run(args,check=True)
q(sys.argv[2:],sys.argv[1])
t=open(sys.argv[1],encoding='utf-8',errors='replace').read()
print(len(t))
