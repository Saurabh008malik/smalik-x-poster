import anim
from maps12 import COAST, JORDAN, DEADSEA
def m1(out, secs=20):
    # the ark's journey (1 Samuel 4-7): Shiloh -> Ebenezer/Aphek -> Ashdod -> Gath -> Ekron -> Beth Shemesh -> Kiriath Jearim
    stops = [('Shiloh', 35.29, 32.055), ('Aphek', 34.93, 32.105), ('Ashdod', 34.70, 31.755), ('Gath', 34.85, 31.70),
             ('Ekron', 34.85, 31.78), ('Beth Shemesh', 34.975, 31.75), ('Kiriath Jearim', 35.10, 31.81)]
    return anim.journey_map(out, 'The Journey of the Ark', 'From Shiloh to the battle, through three Philistine cities, and home by Beth Shemesh (1 Samuel 4-7). Places approximate; route simplified.',
        stops, (34.45, 35.75, 31.55, 32.25), rivers=[COAST, JORDAN, DEADSEA], secs=secs,
        label_side={'Shiloh': 'r', 'Aphek': 'a', 'Ashdod': 'l', 'Gath': 'b', 'Ekron': 'a', 'Beth Shemesh': 'b', 'Kiriath Jearim': 'r'})
def m2(out, secs=22):
    # Samuel's yearly circuit (1 Samuel 7:16-17): a closed loop from Ramah and home again
    stops = [('Ramah', 35.233, 31.850), ('Bethel', 35.222, 31.930), ('Gilgal', 35.48, 31.86), ('Mizpah', 35.205, 31.886), ('home to Ramah', 35.233, 31.851)]
    return anim.journey_map(out, 'Samuel\u2019s Yearly Circuit', 'Bethel, Gilgal, Mizpah, and home to Ramah (1 Samuel 7:16-17). Ramah, Mizpah and Gilgal: places uncertain; route simplified.',
        stops, (34.95, 35.70, 31.70, 32.08), rivers=[JORDAN, DEADSEA], secs=secs,
        label_side={'Ramah': 'b', 'Bethel': 'r', 'Gilgal': 'r', 'Mizpah': 'l', 'home to Ramah': 'r'})
