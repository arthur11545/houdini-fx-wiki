"""Export trusted Windows certificate stores for older pip; never disable TLS."""
import pathlib
import ssl

target = pathlib.Path('.local/windows-ca.pem')
target.parent.mkdir(exist_ok=True)
certs = []
for store in ('ROOT', 'CA'):
    for cert, encoding, trust in ssl.enum_certificates(store):
        if encoding == 'x509_asn' and (trust is True or '1.3.6.1.5.5.7.3.1' in trust):
            certs.append(ssl.DER_cert_to_PEM_cert(cert))
target.write_text(''.join(certs), encoding='ascii')
print(f'Exported {len(certs)} system trust certificates to {target}')
