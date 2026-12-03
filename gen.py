import os
D="/home/hatch/workspace/projects/blomz-atelier-invitations"
TPL=open(os.path.join(D,"template.html")).read()
themes={
 "clouds": dict(name="Clouds", bg="#EEF1FB", ink="#2E3A5C", accent="#7C8FD4", soft="#DCE4F7", seal="#7C8FD4"),
 "white-garden": dict(name="White Garden", bg="#F7F5EE", ink="#33402F", accent="#7A8B6F", soft="#E7EBDD", seal="#7A8B6F"),
 "photo-booth": dict(name="Photo Booth", bg="#FBF6EF", ink="#3A2E28", accent="#C08552", soft="#F1E4D3", seal="#C08552"),
}
for slug,t in themes.items():
    html=TPL
    for k,v in t.items(): html=html.replace("{{"+k+"}}", v)
    html=html.replace("{{slug}}", slug)
    open(os.path.join(D,slug,"index.html"),"w").write(html)
    print(slug,"ok")
