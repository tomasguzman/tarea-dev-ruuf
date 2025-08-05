from typing import List, Tuple, Dict
import json

#Funcion auxiliar para no repetir codigo
def panel_no_rotate(p_w: int, p_h: int,
                    r_w: int, r_h: int) -> int:
    
    total_panels= int(r_w/p_w)*int(r_h/p_h)
    return total_panels

def panel_one_rotation(p_w: int, p_h: int,
                    r_w: int, r_h: int) -> int:
    
    total_panels=panel_no_rotate(p_w, p_h,r_w, r_h)

    #Miramos en donde nos sobra espacio para meter la version del panel rotada
    if r_w%p_w<=r_h%p_h:
        new_size=r_h%p_h
        total_rest=panel_no_rotate(p_h,p_w,r_w,new_size)
    else:
        new_size=r_w%p_w
        total_rest=panel_no_rotate(p_h,p_w,new_size,r_h)

    return total_panels+total_rest


def calculate_panels(p_w: int, p_h: int, 
                    r_w: int, r_h: int) -> int:
    
    # Estimo que la orientacion del grueso de paneles es reelevante,
    # asi que deberiamos probar rellenar todo en ambas direcciones y el espacio restante rellenarlo
    # si es posible, para no sobre complicar el codigo haremos ambos casos y luego retornaremos el max panels entre ambos
    normal=panel_one_rotation(p_w, p_h, r_w, r_h)
    rotated=panel_one_rotation(p_h, p_w, r_w, r_h)

    return max(normal,rotated)

# Entiendo que debo viajar por este triangulo cuadrado por cuadrado desde su base, pues es la mejor forma
# de no perder espacio util (partir de su cuspide no tiene sentido, asi que.)
def calculate_panels_triangle(p_w: int, p_h: int, 
                              base: int, height: int) -> int:
    total = 0
    y = 0

    #Avanzamos a lo largo del triangulo rellenandolo (area rectangular por area rectangular)
    while y + p_h <= height:
        current_height = y + p_h
        width_here = int(base * (current_height / height))

        normal = panel_one_rotation(p_w, p_h, width_here, p_h)
        rotated = panel_one_rotation(p_h, p_w, width_here, p_h)

        total += max(normal, rotated)
        y += p_h

    return total


def run_tests() -> None:
    with open('test_cases.json', 'r') as f:
        data = json.load(f)
        test_cases: List[Dict[str, int]] = [
            {
                "panel_w": test["panelW"],
                "panel_h": test["panelH"],
                "roof_w": test["roofW"],
                "roof_h": test["roofH"],
                "expected": test["expected"]
            }
            for test in data["testCases"]
        ]
    
    print("Corriendo tests:")
    print("-------------------")
    
    for i, test in enumerate(test_cases, 1):
        result = calculate_panels(
            test["panel_w"], test["panel_h"], 
            test["roof_w"], test["roof_h"]
        )
        passed = result == test["expected"]
        
        print(f"Test {i}:")
        print(f"  Panels: {test['panel_w']}x{test['panel_h']}, "
              f"Roof: {test['roof_w']}x{test['roof_h']}")
        print(f"  Expected: {test['expected']}, Got: {result}")
        print(f"  Status: {'✅ PASSED' if passed else '❌ FAILED'}\n")


def main() -> None:
    print("🐕 Wuuf wuuf wuuf 🐕")
    print("================================\n")
    
    run_tests()


if __name__ == "__main__":
    main()
