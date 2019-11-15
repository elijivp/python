import wget

print('Beginning file download with wget module')

url_parts = ['https://traditio.wiki/krylov/ww-', '.html']
name_parts = [ 'a', 'b', 'v', 'g', 'd', 'e', 'zh', 'z', 'i', 'ji', 'k', 'l', 'm', 'n', 'o', 'p', 'r', 's', 't', 'u', 'f', 'h', 'tc', 'ch', 'sh', 'sczh', 'y', 'je', 'ju', 'ja' ]

for n in name_parts:
  url = url_parts[0] + n + url_parts[1]

  wget.download(url, '/home/elijah/temp/wget/ww-' + n + '.html')

print('Download finished')