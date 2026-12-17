import requests 
import argparse 
import sys 
import urllib3
import time

urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
parser = argparse.ArgumentParser(description="this tool for check url that redirect to the main domain or to specific url")
parser.add_argument("-l","--list",help="url file")
parser.add_argument("-o","--output",help="save output",default="result.txt")
parser.add_argument("-sc","--status_code",help="exception status code <404,403...>")
parser.add_argument("-d","--delay",type=float,help="set a time between the requests")
parser.add_argument("-time_out",type=float,help="request time out the default= 10",default=10)
parser.add_argument("-RT","--remove_text",help="remove the page that contain this text")

arg= parser.parse_args()


headers = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
                  "AppleWebKit/537.36 (KHTML, like Gecko) "
                  "Chrome/115.0.0.0 Safari/537.36",
    "Accept": "text/html,application/xhtml+xml,application/xml;q=0.9,"
              "image/avif,image/webp,image/apng,*/*;q=0.8",
    "Accept-Encoding": "gzip, deflate, br",
    "Accept-Language": "en-US,en;q=0.9",
    "Connection": "keep-alive",
    "Upgrade-Insecure-Requests": "1",
    "DNT": "1", 
    "Cache-Control": "no-cache",
}
def Redirect():
    with open(arg.list, "r") as file:
        urls = file.read().splitlines()
    if arg.output:
        with open(arg.output,"w") as o:
            o.write("")
    session = requests.session()
    redirect =[]
    c=0
    size= len(urls)

    for url in urls:
        try:
            if arg.delay:
                time.sleep(arg.delay)

            r = session.get(url, verify=False, timeout=arg.time_out,  allow_redirects=True)
            c+=1
            print(r.url+ " " * 50)
            print(f"\033[31m[{c} / {size}]\033[0m \033[32m{str(float((c / size) * 100))[0:4]}%\033[0m")
            print("\033[F\033[K\033[F\033[K", end="")
            if arg.status_code:
                if str(r.status_code) in (str(arg.status_code)).split(','):
                    continue
            if arg.remove_text:
                if arg.remove_text in r.text:
                    continue 
            
            if (r.url == url):
                with open(arg.output,"a") as o:
                    o.write(r.url+"\n")
            else:
                if r.url not in redirect:
                    redirect.append(r.url)       
            

        except requests.RequestException as e:
            print(f"Error with URL {url}: {e}")
            print(f"\033[31m[{c} / {size}]\033[0m \033[32m{str(float((c / size) * 100))[0:4]}%\033[0m")
            print("\033[F\033[K\033[F\033[K", end="")
        except:
            exit(o)
    print("#"*50+"\n"+"Redirect Urls:")         
    for i in redirect:print(i)

if "__main__"==__name__:
    Redirect()
