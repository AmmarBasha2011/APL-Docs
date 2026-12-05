استورد jsonschema
مخطط = {"type": "object", "required": ["الاسم"], "properties": {"الاسم": {"type": "string"}}}
jsonschema.validate({"الاسم": "أحمد"}, مخطط)
اطبع("البيانات صحيحة")
حاول:
    jsonschema.validate({"الاسم": 5}, مخطط)
امسك jsonschema.ValidationError:
    اطبع("البيانات غلط")
