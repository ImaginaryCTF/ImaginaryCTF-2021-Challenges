.PHONY : all clean

all: encrypted.zip

encrypted.zip: runme.c
	gcc runme.c -o runme
	bash gen.sh

clean:
	rm -rf encrypted.zip runme
