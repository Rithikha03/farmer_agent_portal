import logging
from odoo import http
from odoo.http import request

from odoo.addons.g2p_registration_portal_base.controllers.main import G2PregistrationPortalBase

_logger = logging.getLogger(__name__)


class CustomIndividualController(G2PregistrationPortalBase):

    ############################################################
    # Create Farmer
    ############################################################

    @http.route(
        "/portal/registration/individual/create/submit",
        type="http",
        auth="user",
        website=True,
        csrf=False,
    )
    def individual_create_submit(self, **kw):

        self.check_roles("Agent")

        try:

            user = request.env.user
            # _logger.info('ssssssssssssssssaaaaaaaaaaaaaaaaaaa')
            _logger.info(kw.get("birthdate"))
            region = request.env["g2p.region"].sudo().search([('name', '=', kw.get("region"))]).id
            district = request.env["g2p.district"].sudo().search([('name', '=', kw.get("district"))]).id

            vals = {
                "name": kw.get("name"),
                "farmer_id": kw.get("farmer_id"),
                "nic_number": kw.get("nic_number"),
                "address": kw.get("address"),

                # New Fields
                "region": region,
                "district": district,
                "birth_place": kw.get("birth_place"),
                "gender": kw.get("gender"),
                "civil_status": kw.get("civil_status"),
                "birthdate": kw.get("birthdate") if kw.get("birthdate") != "" else False,
                "birthdate_not_exact": kw.get("birthdate_not_exact"),
                "occupation": kw.get("occupation"),
                "income": kw.get("income"),
                "phone": kw.get("phone"),
                "email": kw.get("email"),

                # Portal fields
                "is_farmer": True,
                "user_id": user.id,
                "is_registrant": True,
                "is_group": False,
            }

            request.env["res.partner"].sudo().create(vals)

            return request.redirect("/portal/registration/individual")

        except Exception as e:

            _logger.error("Create Farmer Error: %s", e)

            return request.render(
                "g2p_registration_portal_base.error_template",
                {"error_message": "An error occurred. Please try again later."},
            )

    ############################################################
    # Update Farmer
    ############################################################

    @http.route(
        "/portal/registration/individual/update/submit",
        type="http",
        auth="user",
        website=True,
        csrf=False,
    )
    def update_individual_submit(self, **kw):

        self.check_roles("Agent")

        try:

            beneficiary_id = kw.get("beneficiary_id")

            if not beneficiary_id:
                raise ValueError("Missing beneficiary_id")

            partner = request.env["res.partner"].sudo().browse(int(beneficiary_id))

            if partner.exists():
                region = request.env["g2p.region"].sudo().search([
                    ("name", "=", kw.get("region"))
                ]).id

                district = request.env["g2p.district"].sudo().search([
                    ("name", "=", kw.get("district"))
                ]).id

                vals = {
                    "name": kw.get("name"),
                    "farmer_id": kw.get("farmer_id"),
                    "nic_number": kw.get("nic_number"),
                    "address": kw.get("address"),

                    # Same handling as create
                    "region": region,
                    "district": district,
                    "birth_place": kw.get("birth_place"),
                    "gender": kw.get("gender"),
                    "civil_status": kw.get("civil_status"),
                    "birthdate": kw.get("birthdate") if kw.get("birthdate") != "" else False,
                    "birthdate_not_exact": kw.get("birthdate_not_exact"),
                    "occupation": kw.get("occupation"),
                    "income": kw.get("income"),
                    "phone": kw.get("phone"),
                    "email": kw.get("email"),
                }

                partner.write(vals)

            return request.redirect("/portal/registration/individual")

        except Exception as e:

            _logger.error("Update Farmer Error: %s", e)

            return request.render(
                "g2p_registration_portal_base.error_template",
                {"error_message": "An error occurred. Please try again later."},
            )