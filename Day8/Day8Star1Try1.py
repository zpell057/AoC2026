# Star 2 is going to take some thinking. I don't see the optimization pattern yet...
seed = ""
passStart = ""
passLen = ""
with open("input") as f:
    ff = f.read().splitlines()
    seed = ff[0][ff[0].find("Seed: ")+6::].strip()
    passStart = int(ff[1][ff[1].find(":")+2::].strip())
    passLen = int(ff[2][ff[2].find(":")+2::].strip())

N=1
while(len(seed)<(passStart+passLen)):
    seed+=seed[N-1:2*N-1:][::-1]
    N+=1
print(seed[passStart-1:passStart+passLen-1])