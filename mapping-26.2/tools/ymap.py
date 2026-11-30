import re,collections
# Yarn 類別 -> Mojmap(26.2) 類別：由 fabric 與 forge 的 ClassScannerTest 以 mapped 名稱對應
def table(p):
    s=open(p,encoding='utf-8').read()
    imps={i.split('.')[-1]:i for i in re.findall(r'^import ([\w.]+);',s,re.M)}
    out={}
    for m in re.finditer(r'scanner\.\w+\("(\w+)", ([\w.]+)\.class',s):
        n,ref=m.groups();p0=ref.split('.')
        full=imps.get(p0[0]);
        if full: out[n]=full+''.join('.'+x for x in p0[1:])
    return out
M='/home/claude/minecraft-transit-railway/minecraft-mappings/'
fy=table(M+'fabric/1.20.4-generator/src/test/java/org/mtr/mapping/test/ClassScannerTest.java')
fm=table(M+'forge/1.20.4-generator/src/test/java/org/mtr/mapping/test/ClassScannerTest.java')
ymap={fy[n]:fm[n] for n in fy if n in fm}
manual={
'net.minecraft.block.AbstractBlock':'net.minecraft.world.level.block.state.BlockBehaviour',
'net.minecraft.block.Block':'net.minecraft.world.level.block.Block',
'net.minecraft.block.BlockEntityProvider':'net.minecraft.world.level.block.EntityBlock',
'net.minecraft.block.BlockSetType':'net.minecraft.world.level.block.state.properties.BlockSetType',
'net.minecraft.block.FacingBlock':'net.minecraft.world.level.block.DirectionalBlock',
'net.minecraft.block.HorizontalFacingBlock':'net.minecraft.world.level.block.HorizontalDirectionalBlock',
'net.minecraft.block.entity.BlockEntityTicker':'net.minecraft.world.level.block.entity.BlockEntityTicker',
'net.minecraft.block.piston.PistonBehavior':'net.minecraft.world.level.material.PushReaction',
'net.minecraft.client.gl.ShaderProgram':'net.minecraft.client.renderer.ShaderInstance',
'net.minecraft.client.gui.DrawContext':'net.minecraft.client.gui.GuiGraphics',
'net.minecraft.client.gui.screen.ButtonTextures':'net.minecraft.client.gui.components.WidgetSprites',
'net.minecraft.client.gui.screen.narration.NarrationMessageBuilder':'net.minecraft.client.gui.narration.NarrationElementOutput',
'net.minecraft.client.item.ModelPredicateProviderRegistry':'net.minecraft.client.renderer.item.ItemProperties',
'net.minecraft.client.model.ModelData':'net.minecraft.client.model.geom.builders.MeshDefinition',
'net.minecraft.client.model.ModelPartData':'net.minecraft.client.model.geom.builders.PartDefinition',
'net.minecraft.client.model.TexturedModelData':'net.minecraft.client.model.geom.builders.LayerDefinition',
'net.minecraft.client.network.AbstractClientPlayerEntity':'net.minecraft.client.player.AbstractClientPlayer',
'net.minecraft.client.particle.ParticleFactory':'net.minecraft.client.particle.ParticleProvider',
'net.minecraft.client.render.OverlayTexture':'net.minecraft.client.renderer.texture.OverlayTexture',
'net.minecraft.client.render.Tessellator':'com.mojang.blaze3d.vertex.Tesselator',
'net.minecraft.client.render.VertexConsumer':'com.mojang.blaze3d.vertex.VertexConsumer',
'net.minecraft.client.render.VertexConsumerProvider':'net.minecraft.client.renderer.MultiBufferSource',
'net.minecraft.client.render.VertexFormat':'com.mojang.blaze3d.vertex.VertexFormat',
'net.minecraft.client.render.VertexFormatElement':'com.mojang.blaze3d.vertex.VertexFormatElement',
'net.minecraft.client.render.VertexFormats':'com.mojang.blaze3d.vertex.DefaultVertexFormat',
'net.minecraft.client.render.block.entity.BlockEntityRendererFactories':'net.minecraft.client.renderer.blockentity.BlockEntityRenderers',
'net.minecraft.client.render.block.entity.BlockEntityRendererFactory':'net.minecraft.client.renderer.blockentity.BlockEntityRendererProvider',
'net.minecraft.client.render.entity.EntityRendererFactory':'net.minecraft.client.renderer.entity.EntityRendererProvider',
'net.minecraft.client.render.entity.PlayerEntityRenderer':'net.minecraft.client.renderer.entity.player.AvatarRenderer',
'net.minecraft.client.util.InputUtil':'com.mojang.blaze3d.platform.InputConstants',
'net.minecraft.client.util.math.MatrixStack':'com.mojang.blaze3d.vertex.PoseStack',
'net.minecraft.datafixer.DataFixTypes':'net.minecraft.util.datafix.DataFixTypes',
'net.minecraft.entity.EntityDimensions':'net.minecraft.world.entity.EntityDimensions',
'net.minecraft.entity.ItemEntity':'net.minecraft.world.entity.item.ItemEntity',
'net.minecraft.entity.SpawnGroup':'net.minecraft.world.entity.MobCategory',
'net.minecraft.inventory.Inventories':'net.minecraft.world.ContainerHelper',
'net.minecraft.item.ItemGroup':'net.minecraft.world.item.CreativeModeTab',
'net.minecraft.item.ItemStack':'net.minecraft.world.item.ItemStack',
'net.minecraft.network.listener.ClientPlayPacketListener':'net.minecraft.network.protocol.game.ClientGamePacketListener',
'net.minecraft.network.packet.Packet':'net.minecraft.network.protocol.Packet',
'net.minecraft.network.packet.s2c.play.BlockEntityUpdateS2CPacket':'net.minecraft.network.protocol.game.ClientboundBlockEntityDataPacket',
'net.minecraft.registry.Registries':'net.minecraft.core.registries.BuiltInRegistries',
'net.minecraft.registry.RegistryKey':'net.minecraft.resources.ResourceKey',
'net.minecraft.registry.RegistryKeys':'net.minecraft.core.registries.Registries',
'net.minecraft.resource.ResourceFactory':'net.minecraft.server.packs.resources.ResourceProvider',
'net.minecraft.resource.ResourceType':'net.minecraft.server.packs.PackType',
'net.minecraft.scoreboard.ScoreAccess':'net.minecraft.world.scores.ScoreAccess',
'net.minecraft.scoreboard.ScoreHolder':'net.minecraft.world.scores.ScoreHolder',
'net.minecraft.scoreboard.number.BlankNumberFormat':'net.minecraft.network.chat.numbers.BlankFormat',
'net.minecraft.server.command.CommandManager':'net.minecraft.commands.Commands',
'net.minecraft.server.command.ServerCommandSource':'net.minecraft.commands.CommandSourceStack',
'net.minecraft.state.StateManager':'net.minecraft.world.level.block.state.StateDefinition',
'net.minecraft.state.property.Property':'net.minecraft.world.level.block.state.properties.Property',
'net.minecraft.text.Text':'net.minecraft.network.chat.Component',
'net.minecraft.util.Identifier':'net.minecraft.resources.Identifier',
'net.minecraft.util.TypedActionResult':'net.minecraft.world.InteractionResultHolder',
'net.minecraft.util.Util':'net.minecraft.util.Util',
'net.minecraft.util.annotation.MethodsReturnNonnullByDefault':'javax.annotation.ParametersAreNonnullByDefault',
'net.minecraft.util.math.RotationAxis':'com.mojang.math.Axis',
'net.minecraft.util.math.Vec3d':'net.minecraft.world.phys.Vec3',
'net.minecraft.world.GameRules':'net.minecraft.world.level.GameRules',
'net.minecraft.world.World':'net.minecraft.world.level.Level',
'net.minecraft.world.WorldView':'net.minecraft.world.level.LevelReader',
}
