import base64
from configparser import ConfigParser
from typing import NoReturn

from ayugespidertools.exceptions import UnsupportedError

try:
    import mmh3
    import yaml
    from Crypto.Cipher import PKCS1_v1_5 as Cipher_pkcsl_v1_5
    from Crypto.PublicKey import RSA
except ImportError:
    # pip install ayugespidertools[all]
    pass

__all__ = ["AppConfManageMixin", "EncryptMixin"]


class _IniConfigParser(ConfigParser):
    def optionxform(self, optionstr: str) -> str:
        return optionstr


class EncryptMixin:
    @staticmethod
    def mm3_hash128_encode(encode_data: str) -> str:
        o = mmh3.hash128(encode_data)
        hash128_encoded = hex(((o & 0xFFFFFFFFFFFFFFFF) << 64) + (o >> 64))
        return hash128_encoded[2:]

    @staticmethod
    def rsa_encrypt(rsa_public_key: str, encode_data: str) -> str:
        public_key = f"""-----BEGIN PUBLIC KEY-----
            {rsa_public_key}
            -----END PUBLIC KEY-----"""
        a = bytes(encode_data, encoding="utf8")
        rsa_key = RSA.importKey(public_key)
        cipher = Cipher_pkcsl_v1_5.new(rsa_key)
        return str(base64.b64encode(cipher.encrypt(a)), encoding="utf-8")


class AppConfManageMixin:
    @staticmethod
    def hcl_parser(data: str) -> NoReturn:
        raise UnsupportedError(
            "HCL configuration format is not supported. Please use JSON or YAML instead."
        )

    @staticmethod
    def yaml_parser(data: str) -> dict:
        return yaml.safe_load(data)

    @staticmethod
    def xml_parser(data: str) -> NoReturn:
        raise UnsupportedError(
            "XML configuration format is not supported. Please use JSON or YAML instead."
        )

    @staticmethod
    def ini_parser(data: str) -> dict:
        parser = _IniConfigParser(interpolation=None)
        parser.read_string(data)
        return {section: dict(parser[section]) for section in parser.sections()}
