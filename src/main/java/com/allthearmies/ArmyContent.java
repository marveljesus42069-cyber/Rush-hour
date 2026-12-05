package com.allthearmies;

import java.util.function.Function;

import net.minecraft.item.Item;
import net.minecraft.item.Items;
import net.minecraft.registry.RegistryKey;
import net.minecraft.registry.RegistryKeys;
import net.minecraft.util.Identifier;

/**
 * Java-side content registry. Content is being ported from the Bedrock pack
 * in focused groups so each group can be tested independently.
 */
public final class ArmyContent {
    private ArmyContent() {}

    public static final Item TOTEM_OF_NULL = registerItem("totem_of_null", Item::new,
            new Item.Settings().maxCount(1));

    private static Item registerItem(String path, Function<Item.Settings, Item> factory,
                                     Item.Settings settings) {
        RegistryKey<Item> key = RegistryKey.of(RegistryKeys.ITEM,
                Identifier.of(AllTheArmies.MOD_ID, path));
        return Items.register(key, factory, settings);
    }

    public static void register() {
        AllTheArmies.LOGGER.info("Registered initial All The Armies item content.");
    }
}
