"""Phishing URL feature extraction + prediction helper.
Train in notebook, save model.pkl, then: python predict.py <url>"""
import sys, re
def features(url):
    return dict(length=len(url), dots=url.count('.'), https=url.startswith('https'),
        digits=sum(c.isdigit() for c in url), special=len(re.findall(r'[@\-_]',url)))
if __name__=='__main__': print(features(sys.argv[1] if len(sys.argv)>1 else 'https://example.com'))
