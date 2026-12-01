package org.mtr.mapping.mixin;

import net.minecraft.client.player.AbstractClientPlayer;
import net.minecraft.client.renderer.entity.player.AvatarRenderer;
import net.minecraft.world.phys.Vec3;
import org.mtr.mapping.mapper.EntityHelper;
import org.spongepowered.asm.mixin.Mixin;
import org.spongepowered.asm.mixin.injection.At;
import org.spongepowered.asm.mixin.injection.Inject;
import org.spongepowered.asm.mixin.injection.callback.CallbackInfoReturnable;

@Mixin(AvatarRenderer.class)
public abstract class PlayerRendererOffsetMixin {

	@Inject(method = "getPositionOffset(Lnet/minecraft/client/network/AbstractClientPlayer;F)Lnet/minecraft/util/math/Vec3;", at = @At(value = "RETURN"), cancellable = true)
	public void getRenderOffset(AbstractClientPlayer abstractClientPlayerEntity, float f, CallbackInfoReturnable<Vec3> callbackInfoReturnable) {
		if (EntityHelper.HIDDEN_PLAYERS.stream().anyMatch(uuid -> uuid.equals(abstractClientPlayerEntity.getUUID()))) {
			callbackInfoReturnable.setReturnValue(new Vec3(0, -1000, 0));
		}
	}
}
