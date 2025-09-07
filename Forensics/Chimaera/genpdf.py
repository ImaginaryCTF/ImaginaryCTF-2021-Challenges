#!/usr/bin/python

import mPDF
import sys, os, zipfile, random

def buildpdf(comment_content):
    """Mostly generated through `pdf-parser -g` from Didier Stevens, modified a bit to handle injecting our zip file trailer"""
    oPDF = mPDF.cPDF("tmp.pdf")
    oPDF.header('1.4')
    oPDF.stream(5, 0, 'x\x9c+T0Ð3T0\x00A(\x9d\x9cËe¨\x00\x82Eé\\\x85\\\x86`)\x05(\x95\x9c«à\x14Â¥\x1fd\x0e\x94\x0eIã\x82h\x80\x90!¹\\\x1a\x19Æ&)Åñ9\x9a!Y\\®!\\\x81\\\x10MøÍ1B6ÈÈÀ@ÁÄ\x00bXVrIZuQjJ|ZNbzq|bQj|Zbv*\x84[\x0b·#\x90\x0b\x00¿\x05-²', '<</Length %d 0 R/Filter /FlateDecode>>')
    oPDF.indirectobject(6, 0, '118')
    oPDF.indirectobject(4, 0, '<</Type/Page/MediaBox [0 0 612 792]\n/Rotate 0/Parent 3 0 R\n/Resources<</ProcSet[/PDF /Text]\n/Font 9 0 R\n>>\n/Contents 5 0 R\n>>')
    oPDF.indirectobject(3, 0, '<< /Type /Pages /Kids [\n4 0 R\n] /Count 1\n>>')
    oPDF.indirectobject(1, 0, '<</Type /Catalog /Pages 3 0 R\n/Metadata 11 0 R\n>>')
    oPDF.indirectobject(9, 0, '<</R7\n7 0 R>>')
    oPDF.indirectobject(7, 0, '<</BaseFont/WYBDWG+Comic-Sans/FontDescriptor 8 0 R/Type/Font\n/FirstChar 51/LastChar 125/Widths[ 600 600 0 0 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 0\n0 0 0 0 0 0 0 0 0 0 0 0 0 0 0 600\n0 600 0 600 600 600 600 600 600 0 600 600 600 0 0 0\n0 0 600 600 600 0 0 0 0 0 0 600 0 600]\n/Encoding/WinAnsiEncoding/Subtype/Type1>>')
    oPDF.indirectobject(8, 0, '<</Type/FontDescriptor/FontName/WYBDWG+Comic-Sans/FontBBox[-17 -187 618 622]/Flags 33\n/Ascent 622\n/CapHeight 622\n/Descent -187\n/ItalicAngle 0\n/StemV 92\n/AvgWidth 600\n/MaxWidth 600\n/MissingWidth 600\n/XHeight 433\n/CharSet(/a/braceleft/braceright/c/d/e/f/four/g/h/j/k/l/r/s/t/three/underscore)/FontFile3 10 0 R>>')
    oPDF.stream(10, 0, 'x\x9c\x9dU{PT×\x19¿\x0b»÷Þ\x08>ÊzUÄÜKÚ\x84\x98\x00\x85¢\x89\x8dS\x95\x11Dbx¨ D\x10\x1cX\x01y[Ø]Ø\x07°ìòp=\x80À.\x0bì.î.\x04ÃËW\x88ZÅ^¨\x84¨iª\x82db\x9d\x10\x9b&ZGh¤\x9dNÏÍ\\ÆéÙ\x85\x80É\x9fýçÎ=¯ïû~\x8fó\x1d\x01&tÃ\x04\x02\x81GXa~¶$0.\xad\xa0Ø9\x0cä|\x04Ü\x067îew%\x1fË=ÿÁMÄÑ\x9eX\x9d§\x00xº\x03Oaç\x06ò+/xñ\x17°q%T¯Â\x84\x02Á\x96èdËÆ\x03û\x13ßð÷\x0f\x08+<¦(ÊÎ:*õ\r\tþÍfßt\x85ïÂ\x8aoxFqvV\x81¯\x1fú\x91gä\x15\x1eËÏ(\x90Ædç§Ë\x8a}£\x0b\x0b\n}÷ÆùîÏÈ\x92å¥\x15ýtv)âÿ\x97\x03Ã0¯¢bi\x9aäHFfÖÑ\x9cÜ¼Ãª²M\x9b1,\x0e\x8bÇ\x0e`;±pl\x17\x16\x81íÆ"±w±÷°(,\x1a\x0bÅ\x0ea©Øj\x8cÂÄ\x88\x1fL\x88\x15\t¼\x05en"·"·\x87î!î\x1f\n\x03\x85gEn¢ZÑ\'¢Gø{øyb;ÑÄÍ¬àf\x00\x0bÇÙtÖ\x0b\x1e\x1e^+¾\x0b\rÜ\x16\x8a_\x8eË+´*Uk¥\x9d¹Ë\x8f\x07£Q¥ZÙªµ3p\x1c·µ\x1a\xadæ\x8a\x96\x12\x86ß\t\x8fàâà\x19\x88\r8.ùØ@\x87¶«ØPÕ\xa07\x02Òl2YZª\x8d¥fæX§Ì\x98\x07\x12Á¡ßoÚF¢l*ö¨\r>g³m^Ðc\x14~0ºV\x1c\x05ß\x84Ë(\x8bÆ¤Vj5rz+!7j¬\x16£ÉF\x8b\x07ò.\x8c¨núÀe\x0fG\x1f\x9c+9\x9bkgr\x1c\x99¦è¦M-5u²6\x85Ic\x06íäG#=÷&ÿx,½\x91®W\x18´f@Z\x8d&;s\x87\x10o°kMª²ÊJµ\x1eEêÎNm;àã\x17\x9a\x14\x99Ó\x91×«`z\x14=U_T]¯î®îV\x7fPn\x91\x019\x99\x14\x95õö;\x91g.Ò®2á7¬\x00ú\x0e»ÃxD\x08\x14\x12vm\x8b\x12\x15XBóÂ\x08B¦Ñ)\x95&\xad\x03±cÂw|vð\x9fWGM\x1dCôùvK\x1b0\x93í\x1aSYMí\x89j-}D\x16¡\x8a\x07ä»é½W\x19h\x849\x84Ãd´Z5\x06\x193O\x05\x0bßb¡\x07ëu{\x18\x0e\r\'Bïµâ".dÍ,nGÛ,\x1a£\x9c\x11«\x93\xa0\x11\x9f\x0c\x1fñÏØS^\x1aO\x97ÕTé@\x05YfÒ´56Ô\x9dl£?é¸hè\x07äøP~*\x13MÄ\x9a\x8b\x1aR\x01É¯Ù\x1c\x1bÂ\x88µÛ?O\x98¾{Ý1r\x0b\x11ð©pOl¢4\x02\x90\x91i}Ccã\x83Ï.\x0fÕè\x06æë\x80Ï\x9c\x82<pêÏer\x14%éK°îEa^~#\x80÷æ©é èsû/§Î\x8d0½6s\x07¢¼Mc*×ÕèµZú`J\x8c4\x0c\x90¯\x84\x8eÏþgrâ¿S·3\x0e61õ%\x06Ý¼\x0e6æ\x11!\x0eF:(\x95:¤í\x8f\xa0\x1fº@\x8f\rÃ\x0e\'äk\\#÷\x8còÃå\x1a\xad\n\x91jg®ñ\x99xê\x8dØ¾pTÂÊ\x8d¯ó«øUßûÁ\x15\x13·ú?½\x8c\x18\t\x9d%\x16ùIÂù\x12ø\x90úþËÐ\x8d\x8cxÀ\x7fûvÿ7wÜ\x9f\x99þòþÓ\x05\x157³p\x03+à:a"e \x9a\t¸úõ§üz~Ýk\x81ür~\x1d\x14¼\x06\x99\x19è1tÁ)Yu\xad¾ZGKòÃd±àW`Û\x9fË¦IVh\x9dº÷§\x7f\x80Ç`2Þ²\x95üñ¶@oä\r\x19òF/\'¤`\x94K.¤ª\x9cá£®ãW.õ\x7fv¾ç¸n\x8cn>q\x12Ô\x03Òbj1·é\x8ce\rLnsD\x93\x04\x90A\x91\x07B\x99øw\x90\x8b\\\x80\x1dÌ\x14?\x1e\x84»F®;v\x17··ºðÉ\x18>\x14GIù=,|\x85\x857ØL\x17k\x7f\x9d·Ê\x03n7ü\x17ux,±\x1b©Ê¿\x14\x10À£ïÓ\x00ø\x12#\x9e¼\x03FN_\x1e%y\x01qrï¾ýQu$O"~u\n\x95\x93_HàßÔü}êø×¤øUný5BüK\x17\x80JdK?\\|\x88ÿm&õdbWpHxxppØÄ£oïÝû\x8e\x99\x87î\x12N\x00=\x86a;B¿ãg²Íé%/\xa0X·\x84B\x02kñÓ½ÖSM\x8d=]§[.\x80\x8f\x80\xadÚ¡è*m\x95\x82B\x92¯\x94\x10\x8b1~zª\n\x9f\x8a¸\x11\x10\x9b^\x92\x90LÏÓÀÕ²\x8f\xa0È\x0bþ{\\\x87Üú\x84\x0bF\x02Ì\xad\'NìI=\x1c\x85HX\x8d/ÞLHá\x8fõ\x13\x13úÇ$\x17Í\x0f\x12ÒÊ\x85yñ,¬\x85ÍÔ.^4\x8e¿\xa0§×\x18ôNt\x86\x84qp7õñ\x19¸\x95\x7f[¤\x9e\x07×ªµ1p-î0-\x14\x96\x86ó)0\x01µ\xad\x95¢?¼ \x15µ\x94¼\x19\x17Ïò\x81¼X\x04\x9fû-\x81\x13?A\x14%¡¥\x17ffç\x8bàô\x88ÖÓ\x88Ó\x07\x88S~\x0b¾h\rè>§ç\x83\x96H\x86Ï_È\x18ä2\x07\x89ü=Å\x93Ôbo\x99»½´\x1fm\x80=(îW\x9c\x96\x02ý§\x1c}\';\x1b\x0cMÀJ\x9a5-\x8a})É14¿\x8d\x00Ù2Y\x8e¾D¯Õ\x01%P\x19u6ý\x80Þ!\x03Ù$Z\x8b¹\x92<Ö\x81\x1clÕ5I\x1bè¼ÆR;è\'!:3XÑY`ï±·v\x81AçÅ\x80Ý(Kw9\x05rKeyµÒãºj\xa0$Õ¦Ê\x8e±+C7iç\x813\x8eÎ\x81z[\x9dÑ\x00¬À¢5\x94ÔçÔË:Á\x803ØÍ\x94¡}\n\rzc\x0cÕ\x9dÇé¾ÚS2\x90ëL\x0e$\xadÒ\x1ey\x81¼¢\x18H\x9cIÔ,×ÍzqaÃy®·ª\x1fþ@É5\x95*\x97«§õ÷cA(\x19¶3fSÜû\x1dg\x93imSM}\x15 Ë5\x9arU[ù9\x053\\xµ\x9c\x05$\\6ýõìç)·võ1â¿Ýì9sutýw¿»ójÂûª|\t-U\x94)Q\x83-7iÚ\rM\rM\x8dô¹Á\x8f\xad7\x00ùÅhJl®"¯\xa0\x94)V\x97Ô\x1c\x01\x0b½\x80@Ü\x13Ãî\x1c\x01·R<\x11N,ù%ÀõPº\x9aT\x01$z\x96Zz\x01·æ×8¯\x9c[-J `\x17Kñù8L\x85ß\x8aÌø\n\x95\x85{Ë\x02×´~Ø\x86\x0f/c=.\x19==/\x19<\x97cØÿ\x00\x07ã4ò', '<</Filter/FlateDecode\n/Subtype/Type1C/Length %d>>')
    oPDF.stream(11, 0, '<?xpacket begin=\'ï»¿\' id=\'W5M0MpCehiHzreSzNTczkc9d\'?>\n<?adobe-xap-filters esc="CRLF"?>\n<x:xmpmeta xmlns:x=\'adobe:ns:meta/\' x:xmptk=\'XMP toolkit 2.9.1-13, framework 1.6\'>\n<rdf:RDF xmlns:rdf=\'http://www.w3.org/1999/02/22-rdf-syntax-ns#\' xmlns:iX=\'http://ns.adobe.com/iX/1.0/\'>\n<rdf:Description rdf:about="" xmlns:pdf=\'http://ns.adobe.com/pdf/1.3/\' pdf:Producer=\'GPL Ghostscript 9.53.3\'/>\n<rdf:Description rdf:about="" xmlns:xmp=\'http://ns.adobe.com/xap/1.0/\'><xmp:ModifyDate>2021-02-11T19:45:15+01:00</xmp:ModifyDate>\n<xmp:CreateDate>2021-02-11T19:45:15+01:00</xmp:CreateDate>\n<xmp:CreatorTool>UnknownApplication</xmp:CreatorTool></rdf:Description>\n<rdf:Description rdf:about="" xmlns:xapMM=\'http://ns.adobe.com/xap/1.0/mm/\' xapMM:DocumentID=\'uuid:d445d203-a4b5-11f6-0000-010e65029a55\'/>\n<rdf:Description rdf:about="" xmlns:dc=\'http://purl.org/dc/elements/1.1/\' dc:format=\'application/pdf\'><dc:title><rdf:Alt><rdf:li xml:lang=\'x-default\'>Untitled</rdf:li></rdf:Alt></dc:title></rdf:Description>\n</rdf:RDF>\n</x:xmpmeta>\n                                                                        \n                                                                        \n<?xpacket end=\'w\'?>', '<</Type/Metadata\n/Subtype/XML/Length %d>>')
    oPDF.indirectobject(2, 0, "<</Producer(GPL Ghostscript 9.53.3)\n/CreationDate(D:20210211194515+01'00')\n/ModDate(D:20210211194515+01'00')>>")
    oPDF.comment(comment_content)
    oPDF.xrefAndTrailer('1 0 R')
    with open("tmp.pdf", "rb") as f:
        res = f.read()
    os.remove("tmp.pdf")
    return res

def readelf():
    with open("elf", "rb") as f:
        res = f.read()
    return res

def compress(b, type=zipfile.ZIP_LZMA):
    c = zipfile._get_compressor(type)
    r = c.compress(b)
    r += c.flush()
    return r

FAKE_FLAG = "jctf{fake_flags_are_red_flags}"
REAL_FLAG = "1k3_kerber0s}"
def localheader(name, content, compressed=True, sig=b"\x03\x04", extra=b""):
    if compressed:
        clen = len(compress(content))
    else:
        clen = len(content)
    return b''.join([
            bytes.fromhex("504b") + sig + bytes.fromhex("0a000000"), # signature, version made by, gp bit flag
            extra, # If part of central directory: extra bytes for min version needed
            (b"\x0d\x00" if compressed else b"\0\0"), # compression method
            b"\0\0\0\0", # Modification time/date
            zipfile.crc32(content).to_bytes(4, "little"), # checksum
            clen.to_bytes(4, 'little'), # compressed size
            len(content).to_bytes(4, 'little'), # uncompressed size
            len(name.encode()).to_bytes(2, 'little'), # filename length
            b"\0\0", # extra field length
            name.encode()
            ])
def centralheader(name, content, compressed=True):
    local = localheader(name, content, compressed, sig=b"\x01\x02", extra=b"\0\0")
    if name: local = local[:-len(name.encode())]
    return b''.join([
        local,
        b"\0\0", # comment length
        b"\0\0", # disk number of start
        b"\0\0", # internal attributes
        b"\0\0\0\0", # external attributes
        b"\xff\xff\xff\xff", # relative offset of local header, to fixup
        name.encode(), # file name
        ])
def eocd(num_records, cdir_size):
    return b''.join([
        bytes.fromhex("504b0506"), # sig
        b"\0\0", # disk number
        b"\0\0", # central directory disk number
        num_records.to_bytes(2, 'little') * 2, # number of records (this disk and total)
        cdir_size.to_bytes(4, 'little'), # central directory size
        b"\xff\xff\xff\xff", # central directory offset, to fixup
        b"\xff\xff" # comment length, to fixup
        ])
def buildzip(prefix):
    header = prefix + localheader("chimaera.pdf", b"", compressed=False)
    central = b''.join([
        centralheader("notflag.txt", FAKE_FLAG.encode(), compressed=False),
        centralheader("chimaera.pdf", b"", compressed=False),
        ])
    footer = b''.join([
        localheader("notflag.txt", FAKE_FLAG.encode(), compressed=False),
        FAKE_FLAG.encode(),
        localheader("", REAL_FLAG.encode()),
        compress(REAL_FLAG.encode()),
        central,
        eocd(2, len(central))
        ])
    return header, footer


import tqdm
def brute_crc(before, after):
    print("Bruting crc32")
    start = zipfile.crc32(before)
    for guess in tqdm.trange(1<<32):
        if zipfile.crc32(guess.to_bytes(4, "little") + after, start) == guess:
            assert zipfile.crc32(before + guess.to_bytes(4, 'little') + after) == guess
            print("successful crc32 guess:", guess)
            return guess.to_bytes(4, 'little')
    assert False, "Could not find a good crc32"

def fixup(total):
    # eocd comment length
    eocd_idx = total.find(bytes.fromhex("504b0506"))
    eocd_comment_length = len(total) - eocd_idx - 22
    total = total[:eocd_idx + 20] + eocd_comment_length.to_bytes(2, "little") + total[eocd_idx + 22:]

    # central directory offset
    cdir_idx = total.find(bytes.fromhex("504b0102"))
    total = total[:eocd_idx + 16] + cdir_idx.to_bytes(4, "little") + total[eocd_idx + 20:]

    # pdf length - local
    pdf_length = len(total) - total.find(b"%PDF")
    pdf_localheader_idx = total.find(bytes.fromhex("504b0304"))
    total = total[:pdf_localheader_idx + 18] + pdf_length.to_bytes(4, "little") * 2 + total[pdf_localheader_idx + 26:]
    # pdf length - central
    pdf_cheader_idx = total.find(b".txt" + bytes.fromhex("504b0102")) + 4
    total = total[:pdf_cheader_idx + 20] + pdf_length.to_bytes(4, "little") * 2 + total[pdf_cheader_idx + 28:]

    # central directory items: local header offsets
    notflag_rel_idx = total.find(b"\xff\xff\xff\xffnotflag.txt")
    notflag_localheader_idx = total.find(b"notflag.txt") - 30
    total = total[:notflag_rel_idx] + notflag_localheader_idx.to_bytes(4, "little") + total[notflag_rel_idx + 4:]

    chimaera_rel_idx = total.find(b"\xff\xff\xff\xffchimaera.pdf")
    chimaera_localheader_idx = total.find(b"chimaera.pdf%PDF") - 30
    total = total[:chimaera_rel_idx] + chimaera_localheader_idx.to_bytes(4, "little") + total[chimaera_rel_idx + 4:]

    # pdf checksum - local + central keep last for crc bruteforce
    pdf_content = b"%PDF" + total.split(b"%PDF", 1)[1]
    c_crc_idx = pdf_content.find(b"chimaera.pdf") - 30
    crc = brute_crc(pdf_content[:c_crc_idx], pdf_content[c_crc_idx + 4:])
    # crc = (3597714260).to_bytes(4, "little")

    total = total[:chimaera_localheader_idx + 14] + crc + total[chimaera_localheader_idx + 18:]
    total = total[:pdf_cheader_idx + 16] + crc + total[pdf_cheader_idx + 20:]

    return total

def write(x):
    with open("chimaera.pdf", "wb") as f:
        f.write(x)

if __name__ == '__main__':
    binary = readelf()
    header, footer = buildzip(binary)
    pdf = buildpdf(footer.decode("latin1"))
    total = fixup(header + pdf)
    write(total)
