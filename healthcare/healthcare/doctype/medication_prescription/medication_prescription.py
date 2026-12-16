import frappe
from frappe.model.document import Document
from frappe.utils import today


class MedicationPrescription(Document):
	def validate(self):
		if not self.date_pres:
			self.date_pres = today()
		if not self.prescription_type:
			self.prescription_type = "Internal"
		if not self.status:
			self.status = "Incoming"

		if self.prescription_type == "External":
			self.patient = None
			self.patient_name = (self.patient_name or "").strip()
			self.mobile = (self.mobile or "").strip()
			if not self.patient_name:
				frappe.throw("Patient name is required for external prescriptions.")
			if not self.mobile:
				frappe.throw("Mobile is required for external prescriptions.")
			if not self.get("external_drug_prescription") and not self.get("drug_prescription"):
				frappe.throw("At least one external medication is required.")
		elif not self.patient:
			frappe.throw("Patient is required for internal prescriptions.")
		elif not self.get("drug_prescription"):
			frappe.throw("At least one medication is required for internal prescriptions.")
