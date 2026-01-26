import os
from pathlib import Path
from markdown_blocks import extract_title, markdown_to_html_node


def get_file_content(filepath):
  with open(filepath) as f:
    return f.read()


def write_file_content(filepath, content):
  dest_dir_path = os.path.dirname(filepath)
  if dest_dir_path != "":
     os.makedirs(dest_dir_path, exist_ok=True)
  with open(filepath, "w") as f:
    f.write(content)


def generate_page(from_path, template_path, dest_path, basepath):
    print(f" * {from_path} {template_path} -> {dest_path}")
    markdown = get_file_content(from_path)
    template = get_file_content(template_path)
    content = markdown_to_html_node(markdown).to_html()
    title = extract_title(markdown)
    template = template.replace(r"{{ Title }}", title)
    template = template.replace(r"{{ Content }}", content)
    template = template.replace('href="/', 'href="' + basepath)
    template = template.replace('src="/', 'src="' + basepath)
    write_file_content(dest_path, template)


def generate_pages_recursive(dir_path_content, template_path, dest_dir_path, basepath):
    for filename in os.listdir(dir_path_content):
        from_path = os.path.join(dir_path_content, filename)
        dest_path = os.path.join(dest_dir_path, filename)
        if os.path.isfile(from_path):
            dest_path = Path(dest_path).with_suffix(".html")
            generate_page(from_path, template_path, dest_path, basepath)
        else:
            generate_pages_recursive(from_path, template_path, dest_path, basepath)