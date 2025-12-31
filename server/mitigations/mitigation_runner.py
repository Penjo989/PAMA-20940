from loguru import logger

from config import *
from server.mitigations.captcha import Captcha
from server.mitigations.lockout import Lockout
from server.mitigations.mitigation import Mitigation
from server.mitigations.pepper import Pepper
from server.mitigations.rate_limiting import RateLimiting
from server.mitigations.totp import Totp


class MitigationRunner(Mitigation):
    """
    Class for running mitigations which is itself a mitigation
    """
    def __init__(self, mitigations):
        super(MitigationRunner, self).__init__()
        self.mitigation_dict = {LOCKOUT: Lockout, CAPTCHA: Captcha, PEPPER: Pepper, RATE_LIMITTING: RateLimiting,
                                TOTP: Totp}
        self.mitigations = self.build_mitigations(mitigations)

    def build_mitigations(self, mitigations):
        """
        initialize mitigations objects
        :param mitigations: names of mitigations
        :return: mitigation objects
        """
        mitigations_objects = []
        self.captcha_mitigation = None
        self.totp_mitigation = None

        for mitigation in mitigations:
            # check if mitigation is declared
            if mitigation not in self.mitigation_dict:
                raise ValueError("Unknown mitigation %s" % mitigation)

            # create mitigation object and add it to list
            mitigation_object = self.mitigation_dict[mitigation]()
            mitigations_objects.append(mitigation_object)

            if mitigation == CAPTCHA:
                self.captcha_mitigation = mitigation_object

            if mitigation == TOTP:
                self.totp_mitigation = mitigation_object

        return mitigations_objects

    def run(self, username):
        super().reset()

        # run all mitigations and save result
        for mitigation in self.mitigations:
            mitigation.run(username)

            if mitigation.result == False:
                logger.info(f"mitigation {mitigation} has caught a violation")
                self.result = False

            self.responses += mitigation.responses

            # if mitigation password is not empty, then it is pepper secret code.
            if mitigation.password:
                self.password = mitigation.password

