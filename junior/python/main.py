from typing import List, Tuple, Dict
import json

#Funcino Auxiliar
def panel_in_space(panel_width: int, panel_height: int,
                    roof_width: int, roof_height: int) -> int:
    
    total_panels= int(panel_width/roof_width)*int(panel_height/roof_height)
    return total_panels


def calculate_panels(panel_width: int, panel_height: int, 
                    roof_width: int, roof_height: int) -> int:
    
    # Estimo que la orientacion del grueso de paneles es reelevante,
    # asi que deberiamos probar rellenar todo en ambas direcciones y el espacio restante rellenarlo
    # si es posible, para no sobre complicar el codigo haremos ambos casos y luego retornaremos el max panels entre ambos

        
    
    return 0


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
