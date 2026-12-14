from random import randrange

lottoNumber=randrange(1,10)
print(lottoNumber)

from random import randrange as randRange
lottoNumber2=randRange(1,11)
for i in range(50):
    lottoNumber2=randRange(1,11)
    print(lottoNumber2)

