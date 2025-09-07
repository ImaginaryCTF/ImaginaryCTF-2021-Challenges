.PHONY : all clean

all: story.txt

story.txt: Makefile gen.py reference.txt
	python gen.py

clean:
	rm -rf story.txt
