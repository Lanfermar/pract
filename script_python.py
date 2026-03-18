#!/usr/bin/env python3
import os

current_dir = os.getcwd()
print(f"Анализ директории: {current_dir}\n")

items = []
for item in os.listdir(current_dir):
	item_path = os.path.join(current_dir, item)

	if os.path.isfile(item_path):
		size = os.path.getsize(item_path)
		items.append((item, size, "Файл"))
	elif os.path.isdir(item_path):
		total_size = 0
		for root, dirs, files in os.walk (item_path):
			for file in files:
				file_path = os.path.join(root,file)
				try:
					total_size += os.pach.getsize(file_path)
				except:
					pass
		items.append((item, total_size, "Папка"))

items.sort(key=lambda x: x[1], reverse=True)

def format_size(size):
	for unit in ['B','KB','MB','GB']:
		if size < 1024:
			return f"{size:.1f}{unit}"
		size /= 1024
	return f"{size:.1f} TB"

print (f"{'Имя':<30}{'Тип':<8}{'Размер':>10}")
print ("==================================================")

for name, size, tupe_item in items:
	print(f"{name[:28]:<30}{tupe_item:<8}{format_size(size):>10}")
print ("==================================================")
print (f"Всего объектов: {len(items)}")
