import csv

rows = [
["Q001","What was Titan Company's consolidated revenue from operations in FY26?","Titan Company Limited","FY26","numeric","87584","₹ crore","376","consolidated","Statement of Profit and Loss"],
["Q002","By what percentage did Titan Company's consolidated revenue from operations grow from FY25 to FY26?","Titan Company Limited","FY25-FY26","comparison","44.87","%","376","consolidated","Calculated using FY25 and FY26 revenue"],
["Q003","Which firm was Titan Company's statutory auditor for FY26?","Titan Company Limited","FY26","text/disclosure","B S R & Co. LLP","firm name","364","consolidated","Independent Auditor's Report"],
["Q004","What was Titan Company's consolidated profit before tax in FY26?","Titan Company Limited","FY26","numeric","6801","₹ crore","376","consolidated","PBT, not PAT"],
["Q005","What was Titan Company's consolidated profit after tax in FY26?","Titan Company Limited","FY26","trap","5073","₹ crore","376","consolidated","PAT, not PBT"],
["Q006","What was Asian Paints' consolidated profit after tax in FY26?","Asian Paints Limited","FY26","numeric","4394.69","₹ crore","233","consolidated","Statement of Profit and Loss"],
["Q007","What was Asian Paints' consolidated revenue from operations in FY26?","Asian Paints Limited","FY26","numeric","35583.54","₹ crore","233","consolidated","Excludes other income"],
["Q008","By what percentage did Asian Paints' consolidated revenue from operations grow from FY25 to FY26?","Asian Paints Limited","FY25-FY26","comparison","4.95","%","233","consolidated","Calculated using revenue from operations"],
["Q009","What was Asian Paints' consolidated EBITDA in FY26?","Asian Paints Limited","FY26","numeric","7419.72","₹ crore","233","consolidated","Statement of Profit and Loss"],
["Q010","What was Asian Paints' consolidated profit before tax in FY26?","Asian Paints Limited","FY26","numeric","6003.44","₹ crore","233","consolidated","After exceptional items"],
["Q011","By what percentage did Asian Paints' consolidated profit before tax grow from FY25 to FY26?","Asian Paints Limited","FY25-FY26","comparison","17.64","%","233","consolidated","Calculated using PBT"],
["Q012","What was Asian Paints' consolidated basic earnings per share in FY26?","Asian Paints Limited","FY26","numeric","45.12","₹ per share","233","consolidated","Basic EPS, not diluted EPS"],
["Q013","What was Asian Paints' standalone profit after tax in FY26?","Asian Paints Limited","FY26","trap","4244.17","₹ crore","184","standalone","Do not confuse with consolidated PAT"],
["Q014","What is the Corporate Identification Number (CIN) of Asian Paints Limited?","Asian Paints Limited","FY26","text/disclosure","L24220MH1945PLC004598","CIN","184","company information","CIN shown with standalone financial statements"],
["Q015","By what percentage did Asian Paints' standalone revenue from operations grow from FY25 to FY26?","Asian Paints Limited","FY25-FY26","comparison","4.12","%","184","standalone","Calculated using standalone revenue"],
["Q016","What was Asian Paints' standalone EBITDA margin in FY26, using revenue from operations as the denominator?","Asian Paints Limited","FY26","ratio","23.12","%","184","standalone","EBITDA divided by revenue from operations"],
["Q017","What was Asian Paints' consolidated EBITDA margin in FY26, using revenue from operations as the denominator?","Asian Paints Limited","FY26","ratio","20.85","%","233","consolidated","EBITDA divided by revenue from operations"],
["Q018","What portion of Asian Paints' consolidated FY26 profit for the year was attributable to owners of the company?","Asian Paints Limited","FY26","trap","4325.35","₹ crore","233","consolidated","Distinguish owners' profit from total PAT"],
["Q019","What was Asian Paints' consolidated FY26 profit after tax as a percentage of total income?","Asian Paints Limited","FY26","ratio","12.10","%","233","consolidated","PAT divided by total income"],
["Q020","Which firm was Asian Paints Limited's statutory auditor for FY26?","Asian Paints Limited","FY26","text/disclosure","Deloitte Haskins & Sells LLP","firm name","112","standalone","Statutory Auditors disclosure"],
]

with open("data/questions.csv", "w", newline="", encoding="utf-8-sig") as f:
    writer = csv.writer(f)
    writer.writerow(["id","question","company","fiscal_year","type","gold_answer","unit","page","scope","notes"])
    writer.writerows(rows)

print("Successfully created questions.csv with", len(rows), "questions.")
