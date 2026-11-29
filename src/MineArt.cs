using System;
using System.Collections.Generic;
using System.IO;
using SuperFantasyKingdom.Buildings;
using UnityEngine;
using Object = UnityEngine.Object;

namespace MineshaftUpgrades
{
    internal static class MineArt
    {
        private static readonly Dictionary<(Site, int), Sprite[]> Art =
            new Dictionary<(Site, int), Sprite[]>();
        private static readonly List<Texture2D> Textures = new List<Texture2D>();
        private static readonly HashSet<MineAppearance> Active = new HashSet<MineAppearance>();

        internal static void Load()
        {
            var assembly = typeof(MineArt).Assembly;
            foreach (var site in new[] { Site.Stone, Site.Gold, Site.Ooze })
            for (int level = 2; level <= Tier.MaxLevel; level++)
            {
                using (var stream = assembly.GetManifestResourceStream($"MineshaftUpgrades.Art.{site}{level}.png"))
                using (var bytes = new MemoryStream())
                {
                    if (stream == null)
                        throw new InvalidDataException($"Missing sprite atlas for {site} level {level}.");

                    stream.CopyTo(bytes);
                    var texture = new Texture2D(64, 32, TextureFormat.RGBA32, mipChain: false)
                    {
                        filterMode = FilterMode.Point,
                        wrapMode = TextureWrapMode.Clamp
                    };
                    Textures.Add(texture);
                    if (!ImageConversion.LoadImage(texture, bytes.ToArray(), markNonReadable: true) ||
                        texture.width != 64 || texture.height != 32)
                        throw new InvalidDataException($"Invalid sprite atlas for {site} level {level}.");

                    var frames = new Sprite[2];
                    Art.Add((site, level), frames);
                    for (int frame = 0; frame < frames.Length; frame++)
                    {
                        frames[frame] = Sprite.Create(texture, new Rect(frame * 32, 0, 32, 32),
                            new Vector2(0.5f, 0.5f), 16, 0, SpriteMeshType.FullRect);
                        frames[frame].name = $"MineshaftUpgrades.{site}.{level}.{frame}";
                    }
                }
            }
        }

        internal static void Apply(BuildingVein mine, Site site, int level)
        {
            var appearance = mine.GetComponent<MineAppearance>();
            if (level == 1)
            {
                if (appearance != null)
                    appearance.Restore();
                return;
            }
            if (!Art.TryGetValue((site, level), out var frames) || mine.GetSpriteRenderer() == null)
                return;

            if (appearance == null)
            {
                appearance = mine.gameObject.AddComponent<MineAppearance>();
                Active.Add(appearance);
            }
            appearance.SetTier(mine.GetSpriteRenderer(), frames);
        }

        internal static void Forget(MineAppearance appearance) => Active.Remove(appearance);

        internal static void Unload()
        {
            foreach (var appearance in new List<MineAppearance>(Active))
            {
                if (appearance == null)
                    continue;
                appearance.Restore();
                Object.Destroy(appearance);
            }
            Active.Clear();

            foreach (var frames in Art.Values)
            foreach (var frame in frames)
            {
                if (frame != null)
                    Object.Destroy(frame);
            }
            Art.Clear();

            foreach (var texture in Textures)
                Object.Destroy(texture);
            Textures.Clear();
        }
    }

    public sealed class MineAppearance : MonoBehaviour
    {
        private SpriteRenderer source;
        private SpriteRenderer attachments;
        private Sprite[] frames;

        internal void SetTier(SpriteRenderer target, Sprite[] sprites)
        {
            if (attachments == null)
            {
                source = target;
                var layer = new GameObject("Mineshaft tier attachments") { layer = target.gameObject.layer };
                layer.transform.SetParent(target.transform, worldPositionStays: false);
                attachments = layer.AddComponent<SpriteRenderer>();
                attachments.sharedMaterial = target.sharedMaterial;
            }

            frames = sprites;
            enabled = true;
            LateUpdate();
        }

        private void LateUpdate()
        {
            if (source == null || attachments == null || frames == null)
                return;

            // A separate transparent layer keeps the native artist's sprites, animation,
            // tint and highlight in control of the original renderer.
            attachments.enabled = source.enabled && !source.forceRenderingOff;
            attachments.color = source.color;
            attachments.flipX = source.flipX;
            attachments.flipY = source.flipY;
            attachments.sortingLayerID = source.sortingLayerID;
            attachments.sortingOrder = source.sortingOrder + 1;
            var sprite = frames[((int)(Time.time * 3) & 1) != 0 ? 1 : 0];
            if (attachments.sprite != sprite)
                attachments.sprite = sprite;
        }

        internal void Restore()
        {
            if (attachments != null)
                attachments.enabled = false;
            frames = null;
            enabled = false;
        }

        private void OnDestroy()
        {
            if (attachments != null)
                Object.Destroy(attachments.gameObject);
            MineArt.Forget(this);
        }
    }
}
