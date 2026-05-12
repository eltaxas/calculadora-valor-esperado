def calculadora_valor_universal():
    print("--- CALCULADORA DE VALOR PROFESIONAL (ÉLITE) ---")
    print("Válida para: 1X2, Hándicaps, Over/Under, Tenis y NBA")
    
    try:
        tipo = input("\n¿Mercado de 2 o 3 opciones? (Escribe 2 o 3): ").strip()
        
        print("\n[PASO 1] DATOS DE PINNACLE (EL ORÁCULO)")
        if tipo == "2":
            # Para Hándicaps, O/U, Tenis...
            p_a = float(input("Cuota Pinnacle Opción A (ej. Local / Over / +1.5): "))
            p_b = float(input("Cuota Pinnacle Opción B (ej. Visit / Under / -1.5): "))
            p_e = 0
        else:
            # Para 1X2 Fútbol
            p_a = float(input("Cuota Pinnacle Local (1): "))
            p_e = float(input("Cuota Pinnacle Empate (X): "))
            p_b = float(input("Cuota Pinnacle Visitante (2): "))

        # 1. Cálculo de Probabilidades con Margen
        prob_a = 1 / p_a
        prob_b = 1 / p_b
        prob_e = 1 / p_e if tipo == "3" else 0
        total_prob = prob_a + prob_b + prob_e
        
        # 2. Cálculo de Cuotas Justas (Sin Margen)
        c_justa_a = 1 / (prob_a / total_prob)
        c_justa_b = 1 / (prob_b / total_prob)
        c_justa_e = 1 / (prob_e / total_prob) if tipo == "3" else 0
        
        print(f"\n--- CUOTAS REALES (JUSTAS) ---")
        print(f"> Opción A: {c_justa_a:.2f}")
        print(f"> Opción B: {c_justa_b:.2f}")
        if tipo == "3": print(f"> Empate:  {c_justa_e:.2f}")

        # 3. Comparación con tu casa de apuestas
        print("\n" + "-"*30)
        target = input("¿A qué selección vas a apostar? (A / B / E): ").strip().upper()
        cuota_tuya = float(input(f"¿Qué cuota te da tu casa para la selección {target}?: "))

        # Determinar Cuota Justa de la selección elegida
        if target == "A": c_target = c_justa_a
        elif target == "B": c_target = c_justa_b
        else: c_target = c_justa_e
        
        # 4. Cálculo del Yield / EV
        # El EV es (Cuota_Tuya / Cuota_Justa) - 1
        ev = (cuota_tuya / c_target) - 1
        
        print("\n" + "="*40)
        if ev > 0:
            print(f"✅ ¡VALOR DETECTADO! EV (Yield): +{ev*100:.2f}%")
            print(f"Estás comprando a {cuota_tuya:.2f} lo que vale {c_target:.2f}")
        else:
            print(f"❌ SIN VALOR. EV: {ev*100:.2f}%")
            print(f"La cuota {cuota_tuya:.2f} es inferior a la justa de {c_target:.2f}")

    except Exception as e:
        print(f"\nError: {e}. Recuerda usar puntos para decimales.")

    print("\n" + "="*40)
    input("Presiona ENTER para salir...")

if __name__ == "__main__":
    calculadora_valor_universal()