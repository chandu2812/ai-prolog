% Diet suggestions based on disease (GNU Prolog safe version)

diet(diabetes, avoid_sugar_and_eat_whole_grains).
diet(blood_pressure, reduce_salt_and_eat_oats_and_bananas).
diet(obesity, avoid_junk_food_and_eat_vegetables_and_salads).
diet(anemia, eat_spinach_and_beetroot_and_jaggery).
diet(heart_disease, avoid_fat_eat_almonds_and_oats).
diet(acidity, avoid_spicy_food_and_eat_curd_and_bananas).
diet(typhoid, eat_boiled_food_and_soups_and_oral_fluids).
diet(covid, eat_protein_foods_and_vitamin_c_fruits).

suggest_diet(Disease, Diet) :-
    diet(Disease, Diet).
