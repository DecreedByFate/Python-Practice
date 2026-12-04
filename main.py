import json
students_data={}
f=open("D:/pacharm/PythonProject2/scores.csv","r",encoding="utf-8")
lines=f.readlines()
lines=lines[1:]
for line in lines:
    line=line.strip()
    print(line)
    name,subject,score=line.split(",")
    score=int(score)
    if name not in students_data:
        students_data[name]={}
    students_data[name][subject]=score
print("成绩单处理结果")
print(json.dumps(students_data,ensure_ascii=False,indent=4))
a=open("D:/pacharm/PythonProject2/result.json","w",encoding="utf-8")
json.dump(students_data,a,ensure_ascii=False,indent=4)
print(a)
print("每个人总分统计")
for name,subjects in students_data.items():
    total_score=sum(subjects.values())
    print(f"{name}的总分是{total_score}")