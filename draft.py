import re

with open("24 (9).txt", "r") as f:
    v = f.readline()

s = r'(SQRP)+|P(SQRP)+|RP(SQRP)+|QRP(SQRP)+|(SQRP)+|P(SQRP)+S|P(SQRP)+SQ|P(SQRP)+SQR|RP(SQRP)+S|RP(SQRP)+SQ|RP(SQRP)+SQR|QRP(SQRP)+S|QRP(SQRP)+SQ|QRP(SQRP)+SQR'

string = re.findall(s, v)

print(string)
print(len(sorted(string, key=len)[0]))