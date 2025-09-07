nesting_snakes : main.py stuff.pye
	mkdir -p out
	cp main.py stuff.pye out
	cd out && ../env/bin/pyinstaller -F main.py -s --add-data stuff.pye:/ --key EiquuthueGh0kaezao2Thai7ohniuxahyoh6OhL1
	mv out/dist/main nesting_snakes

stuff.pye : stuff.py pyconcrete
	env/bin/pyconcrete-admin.py compile --pye --remove-pyc --source=stuff.py

pyconcrete : env
	git clone https://github.com/Falldog/pyconcrete
	sed "s/link_py_fmt = 'python{version}m'/link_py_fmt = 'python{version}'/g" -i pyconcrete/setup.py
	cd pyconcrete && echo -e "wah8zeeH9weixaen1ipieghooqu5fahkiw9eifae6weoK8cohx\nwah8zeeH9weixaen1ipieghooqu5fahkiw9eifae6weoK8cohx" | ../env/bin/python setup.py install

env :
	python -m venv env
	env/bin/pip install pyinstaller tinyaes

.PHONY : clean

clean :
	rm -rf stuff.pye env pyconcrete nesting_snakes out
