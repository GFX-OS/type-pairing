import json,re,sys
HDR_CSS="/* Type Pairing tool by Andres Ramirez. Styles scoped under .tpt */\n"
RESET=":where(.tpt) :is(a,p,ul,li,h1,h2,h3,button,details,summary,aside){all:revert}\n"
HDR_JS="/* Type Pairing tool by Andres Ramirez */\n"
def build(embed):
    m=re.match(r'<link rel="stylesheet" href="([^"]+)">\n<style>\n(.*?)</style>\n(.*?)<script>\n(.*)</script>\n?$',embed,re.S)
    fonts,css,markup,js=m.groups()
    out_css=HDR_CSS+'@import url("%s");\n'%fonts+RESET+css
    out_js=HDR_JS+'(function(){var m=document.getElementById("tp-mount");if(!m)return;m.innerHTML='+json.dumps(markup.rstrip('\n'))+';\n'+js+'})();\n'
    return out_css,out_js
def unbuild(css,js):
    fonts=re.search(r'@import url\("([^"]+)"\);\n',css).group(1)
    body=css.split(RESET,1)[1]
    s=js[len(HDR_JS):]
    pre='(function(){var m=document.getElementById("tp-mount");if(!m)return;m.innerHTML='
    assert s.startswith(pre); s=s[len(pre):]
    dec=json.JSONDecoder(); markup,end=dec.raw_decode(s); rest=s[end:]
    assert rest.startswith(';\n') and rest.endswith('})();\n'); rest=rest[2:-6]
    return '<link rel="stylesheet" href="%s">\n<style>\n%s</style>\n%s\n<script>\n%s</script>\n'%(fonts,body,markup,rest)
if __name__=="__main__":
    cmd=sys.argv[1]
    if cmd=="unbuild":
        e=unbuild(open(sys.argv[2]).read(),open(sys.argv[3]).read()); open(sys.argv[4],'w').write(e)
    else:
        c,j=build(open(sys.argv[2]).read()); open(sys.argv[3],'w').write(c); open(sys.argv[4],'w').write(j)
