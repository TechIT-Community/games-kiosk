import yaml


def assemble(linkname, theme_background, theme_foreground, display_name, link):
	return f"""
	<a href="{link}" target="_blank">
		<div class="link-big" style="background-color: {theme_background}; color: {theme_foreground};">
			<div class="text">
				{display_name}
			</div>
		</div>
	</a>
	"""

def gen_doc(data):
	head = open("head.html", "r").read()
	tail = open("tail.html", "r").read()
	body = ""
	
	for o in data:
		body+=assemble(*o.values())
	
	return head+body+tail

if __name__ == '__main__':

	with open ("manifest.yaml", "r", encoding="utf-8") as f:
		data = yaml.safe_load(f)
		
		# this gives me something like
		# [{'name': 'Monkeytype', 'theme_background': '#2c2e31', 'theme_foreground': '#e2b714', 'display_name': 'monkeytype', 'link': 'https://monkeytype.com/'}]
	with open ("index.html", "w+", encoding="utf-8") as opf:
		opf.write(gen_doc(data))