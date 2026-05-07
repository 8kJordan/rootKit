from vulns.priv_esc.base import PrivilegeEscalation


class CopyFail(PrivilegeEscalation):
    def __init__(self):
        pass

    def run(self):
        raise NotImplementedError("CopyFail is not implemented yet.")
