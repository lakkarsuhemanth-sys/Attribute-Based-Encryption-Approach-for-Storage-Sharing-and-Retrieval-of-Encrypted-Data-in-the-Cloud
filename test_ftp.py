import ftplib, re

_original_makepasv = ftplib.FTP.makepasv
def _patched_makepasv(self):
    try:
        return _original_makepasv(self)
    except ftplib.error_reply as e:
        msg = str(e)
        if msg.startswith('229'):
            match = re.search(r'\(\|\|\|(\d+)\|\)', msg)
            if match:
                return self.sock.getpeername()[0], int(match.group(1))
        raise e
ftplib.FTP.makepasv = _patched_makepasv

ftp = ftplib.FTP()
ftp.connect('ftp.drivehq.com', 21)
ftp.login('Saketh_k', 'Kannayya137123')
ftp.set_pasv(True)
print('Connected')
print(ftp.nlst('cloudfiles'))
